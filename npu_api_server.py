#!/usr/bin/env python
"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                      🔥 BeastNPU 🔥                         ║
║           OpenAI-Compatible NPU API Server v1.0             ║
║                                                              ║
║  Run local LLMs on Intel Core Ultra NPU                     ║
║  - Zero cloud dependency                                    ║
║  - Automatic web search integration                         ║
║  - OpenAI API compatible                                    ║
║                                                              ║
║  GitHub: https://github.com/yourusername/BeastNPU          ║
║  License: MIT                                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import openvino_genai as ov_genai
import os
from datetime import datetime
import uuid
import threading

# Import web search module
try:
    from web_search_module import search_web, should_search
    SEARCH_ENABLED = True
except Exception as e:
    print(f"[WARNING] Web search disabled: {e}")
    SEARCH_ENABLED = False

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False
CORS(app)

model_pipeline = None
lock = threading.Lock()
INTERNET_MODE = True  # Set to False to disable web search

@app.route('/health', methods=['GET'])
@app.route('/v1/health', methods=['GET'])
def health():
    return jsonify({'status': 'ready'})

@app.route('/v1/models', methods=['GET'])
def list_models():
    return jsonify({
        'object': 'list',
        'data': [{'id': 'tinyllama-npu-int4', 'object': 'model', 'created': int(datetime.now().timestamp()), 'owned_by': 'local'}]
    })

@app.route('/v1/internet', methods=['GET'])
def internet_status():
    """Check if internet/web search is enabled"""
    return jsonify({
        'internet_enabled': INTERNET_MODE and SEARCH_ENABLED,
        'web_search_available': SEARCH_ENABLED,
        'mode': 'hybrid' if (INTERNET_MODE and SEARCH_ENABLED) else 'local_only'
    })

@app.route('/v1/internet', methods=['POST'])
def toggle_internet():
    """Toggle internet mode"""
    global INTERNET_MODE
    data = request.get_json()
    enabled = data.get('enabled', True)
    INTERNET_MODE = enabled and SEARCH_ENABLED
    
    return jsonify({
        'internet_enabled': INTERNET_MODE,
        'status': 'enabled' if INTERNET_MODE else 'disabled',
        'mode': 'hybrid' if (INTERNET_MODE and SEARCH_ENABLED) else 'local_only'
    })

@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    if not model_pipeline:
        return jsonify({'error': 'Model not loaded'}), 503

    data = request.get_json()
    messages = data.get('messages', [])
    
    if not messages:
        return jsonify({'error': 'No messages'}), 400
    
    # Extract last user message
    text = ""
    for msg in reversed(messages):
        if msg.get('role') == 'user':
            text = msg.get('content', '')
            break
    
    if not text:
        return jsonify({'error': 'No user message'}), 400
    
    # Try web search if enabled and query needs it
    search_result = None
    if INTERNET_MODE and SEARCH_ENABLED and should_search(text):
        try:
            search_result = search_web(text)
        except Exception as e:
            print(f"[Search error] {e}")
    
    # Enhance prompt with search results if available
    prompt = text
    if search_result:
        prompt = f"{text}\n\n[Recent information: {search_result}]"
    
    # Limit size
    if len(prompt) > 3072:
        prompt = prompt[:3072]
    
    # Generate
    gen_config = ov_genai.GenerationConfig()
    gen_config.max_new_tokens = min(int(data.get('max_tokens', 256)), 256)
    gen_config.temperature = float(data.get('temperature', 0.7))
    gen_config.top_p = float(data.get('top_p', 0.9))
    gen_config.do_sample = True
    
    with lock:
        try:
            result = model_pipeline.generate(prompt, gen_config)
        except Exception as e:
            try:
                result = model_pipeline.generate(text[:100], gen_config)
            except:
                result = f"Error: {str(e)[:100]}"
    
    return jsonify({
        'id': f"chatcmpl-{uuid.uuid4().hex[:12]}",
        'object': 'text_completion',
        'created': int(datetime.now().timestamp()),
        'model': 'tinyllama-npu-int4',
        'choices': [{
            'index': 0,
            'message': {'role': 'assistant', 'content': result},
            'finish_reason': 'stop'
        }],
        'usage': {'prompt_tokens': len(text) // 4, 'completion_tokens': len(result) // 4, 'total_tokens': (len(text) + len(result)) // 4},
        'web_search_used': search_result is not None,
        'web_source': 'Wikipedia/DuckDuckGo' if search_result else None
    })

if __name__ == '__main__':
    print("Loading model...")
    model_pipeline = ov_genai.LLMPipeline('./tinyllama-npu-int4', 'NPU', CACHE_DIR='./ov_cache', MAX_PROMPT_LEN=1024)
    model_pipeline.start_chat()
    print("Model loaded. Starting server on port 5000...")
    app.run(port=5000, debug=False, threaded=True)
