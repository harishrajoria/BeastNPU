# NPU LLM API Server - Universal Setup

Run local LLMs on Intel Core Ultra NPU with OpenAI-compatible API endpoints.

## Quick Start

```bash
# 1. Install dependencies
pip install openvino-genai flask flask-cors

# 2. Start the API server
python npu_api_server.py
```

Server will start at: `http://127.0.0.1:5000`

## API Endpoints

### OpenAI-Compatible Endpoints

**Chat Completions** (Recommended)
```
POST /v1/chat/completions
```
Example:
```bash
curl http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [{"role": "user", "content": "Hello!"}],
    "temperature": 0.7,
    "max_tokens": 512
  }'
```

**Text Completions**
```
POST /v1/completions
```

**List Models**
```
GET /v1/models
```

**Server Info**
```
GET /v1/info
```

**Health Check**
```
GET /health
GET /v1/health
```

## Connect to UIs

### Odysseus Chat
1. Open Odysseus at http://127.0.0.1:7000
2. Settings → Add Local Models → LLM
3. Enter endpoint: `http://127.0.0.1:5000/v1`
4. Click "Test" to verify
5. Click "Add"

### OpenUI / LiteLLM / Any OpenAI-Compatible Client
- Base URL: `http://127.0.0.1:5000/v1`
- Model: `tinyllama-npu-int4` (or check `/v1/models`)
- Supports: `temperature`, `max_tokens`, `top_p`, `stream`

## Configuration

**GET** `/v1/config` - View current settings
**PUT** `/v1/config` - Update settings

```bash
curl -X PUT http://127.0.0.1:5000/v1/config \
  -H "Content-Type: application/json" \
  -d '{
    "max_prompt_len": 1024,
    "min_response_len": 512
  }'
```

## Terminal Usage (Without UI)

```python
import requests

response = requests.post('http://127.0.0.1:5000/v1/chat/completions', json={
    'messages': [{'role': 'user', 'content': 'What is 2+2?'}],
    'temperature': 0.7,
    'max_tokens': 100
})

print(response.json()['choices'][0]['message']['content'])
```

## Performance Tips

- **First run**: Model compilation caches to `./ov_cache/` (takes few minutes)
- **Subsequent runs**: Uses cached compiled blob (much faster)
- Adjust `max_prompt_len` and `min_response_len` for memory vs performance
- Use `temperature=0` for deterministic responses
- Set `max_tokens` to control response length

## Available Models

- `tinyllama-npu-int4` - TinyLLama 1.1B (INT4, optimized for NPU)
- `tinyllama-1.1b-chat-v1.0-gpu` - TinyLLama 1.1B (GPU fallback)

## Notes

- Server uses threading lock for thread-safe generation
- Supports streaming and non-streaming responses
- Compatible with any OpenAI-compatible client library
- Models run on Intel NPU for efficiency
