# NPU Setup - Complete Guide

Your Intel Core Ultra processor has an NPU (Neural Processing Unit). This guide shows how to run local LLMs on it via API.

---

## ⚡ 2-Minute Setup

```bash
# 1. Start the API server
python npu_api_server.py

# 2. Connect from Odysseus
#    URL: http://127.0.0.1:5000/v1
#    Model: tinyllama-npu-int4

# 3. Chat with your local NPU model
```

Done! No cloud, no internet, everything runs locally.

---

## 📋 System Requirements

- **Processor**: Intel Core Ultra (with NPU)
- **Python**: 3.10+ (tested on 3.14.6)
- **Storage**: 1-5 GB (depending on model size)
- **RAM**: 8 GB+ (8GB okay, 16GB recommended)

---

## 🎯 What You Have

| Component | Purpose | Status |
|-----------|---------|--------|
| **npu_api_server.py** | Main API endpoint | ✅ Ready |
| **model_manager.py** | Add/switch models | ✅ Ready |
| **tinyllama-npu-int4/** | Small fast model (0.6 GB) | ✅ Pre-installed |
| **Documentation** | Setup guides + examples | ✅ Complete |

---

## 🚀 Use Cases

### 1. Connect to Odysseus Chat UI
```bash
# Start the API
python npu_api_server.py

# In Odysseus:
# Settings → Model Configuration
# Base URL: http://127.0.0.1:5000/v1
# Model: tinyllama-npu-int4
# Click "Connect"
```

### 2. Use via Python (openai library)
```python
from openai import OpenAI

client = OpenAI(
    api_key="not-needed",
    base_url="http://127.0.0.1:5000/v1"
)

response = client.chat.completions.create(
    model="tinyllama-npu-int4",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

### 3. Use via curl
```bash
curl -X POST http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "tinyllama-npu-int4",
    "messages": [{"role": "user", "content": "Hi!"}]
  }'
```

### 4. Terminal Chat
```bash
python run_npu_genai.py
```

Simple multi-turn conversation in terminal.

---

## 🔄 Switch Models

### Quick Switch (pre-downloaded models)

```bash
# List available models
python model_manager.py list

# Use different installed model
python model_manager.py set ./tinyllama-npu-int4
# or
python model_manager.py set ./mistral-7b-npu-int4
```

### Add New Models

```bash
# Download from HuggingFace
python model_manager.py download mistral-7b
# Wait for download (5-30 min depending on internet)

# Convert to NPU-optimized INT4
python model_manager.py convert ./mistral-7b-npu-int4
# Wait for conversion (5-15 min)

# Use it
python model_manager.py server ./mistral-7b-npu-int4
# API starts immediately with new model
```

**Available models:**
- **TinyLlama 1.1B** (0.6 GB) - Fast, good for testing
- **Phi-2 2.7B** (1.6 GB) - Balanced
- **Mistral 7B** (4.2 GB) - Best quality
- **Neural-Chat 7B** (4 GB) - Intel optimized
- **OpenChat 3.5 7B** (4 GB) - Alternative

**Recommendation**: Start with TinyLlama (fast), upgrade to Mistral (better quality) later.

---

## 📡 API Reference

### Chat Completion (Odysseus compatible)

```bash
POST http://127.0.0.1:5000/v1/chat/completions

{
  "model": "tinyllama-npu-int4",
  "messages": [
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "What is 2+2?"}
  ],
  "max_tokens": 100,
  "temperature": 0.7
}
```

**Response:**
```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "tinyllama-npu-int4",
  "choices": [{
    "message": {"role": "assistant", "content": "2+2 equals 4."},
    "finish_reason": "stop",
    "index": 0
  }],
  "usage": {
    "prompt_tokens": 15,
    "completion_tokens": 8,
    "total_tokens": 23
  }
}
```

### List Models

```bash
GET http://127.0.0.1:5000/v1/models

# Response:
{
  "object": "list",
  "data": [
    {
      "id": "tinyllama-npu-int4",
      "object": "model",
      "created": 1234567890,
      "owned_by": "npu"
    }
  ]
}
```

---

## 🛠️ Troubleshooting

### "Port 5000 already in use"
```bash
# Find what's using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID)
taskkill /PID 1234 /F

# Then restart
python npu_api_server.py
```

### "Model not found"
```bash
# Check installed models
python model_manager.py info

# Verify model directory exists
dir ./tinyllama-npu-int4/
# Should show: config.json, model.onnx, tokenizer.json, etc.
```

### "CUDA not available" or GPU errors
✅ Normal! NPU uses CPU backend, not CUDA. You're good.

### "Token limit exceeded" error
✅ Already fixed! API automatically truncates long messages to fit NPU's 1024-token limit.

### "Slow first request" (15-30 seconds)
✅ Normal! First request compiles the model (cached after). Subsequent requests: 2-5s for small models, 5-10s for 7B.

### Python import errors
```bash
# Install dependencies
pip install flask openai optimum-intel transformers torch

# Try again
python npu_api_server.py
```

---

## 📂 Directory Structure

```
D:\Bold\Infrastructure\NPU\
├── npu_api_server.py              Main API (run this!)
├── model_manager.py               Model management CLI
├── run_npu_genai.py               Terminal chat alternative
├── model_config.json              Current model config
├── tinyllama-npu-int4/            Small model (0.6 GB)
│   ├── model.onnx
│   ├── config.json
│   └── tokenizer.json
├── ov_cache/                      Auto-generated cache (100 MB+)
├── README.md                      Quick start
├── API_USAGE.md                   API endpoints
├── MODEL_MANAGEMENT.md            Detailed model guide
└── ...other docs
```

---

## ✅ Verification

### Test API is running

```bash
# In PowerShell while server is running
curl -X GET http://127.0.0.1:5000/v1/health

# Should return:
# {"status":"ready"}
```

### Test chat

```bash
curl -X POST http://127.0.0.1:5000/v1/chat/completions `
  -H "Content-Type: application/json" `
  -d '{
    "model": "tinyllama-npu-int4",
    "messages": [{"role": "user", "content": "Hi"}]
  }'

# Should return a response
```

---

## 🎓 Learning Path

1. **Day 1**: Get familiar with current setup
   - Run: `python npu_api_server.py`
   - Test with Odysseus or curl
   - See how fast it is locally

2. **Day 2**: Try a better model
   - `python model_manager.py download mistral-7b`
   - `python model_manager.py convert ./mistral-7b-npu-int4`
   - Switch and notice quality improvement

3. **Day 3+**: Integrate into your workflow
   - Use Python `openai` library in scripts
   - Build tools that use local LLM
   - Experiment with different models

---

## 🔐 Security & Privacy

✅ **Completely local** - No data leaves your machine  
✅ **No cloud calls** - All processing on your NPU  
✅ **No internet needed** - Offline inference  
✅ **No tracking** - No telemetry sent  
✅ **No API keys** - Dummy key accepted (security-free for local use)  

Your data never leaves your computer.

---

## 💡 Tips

1. **First run slower** - Model compilation (cached after)
2. **TinyLlama fast** - 2-5 seconds per response (small model)
3. **7B models slower** - 5-10 seconds per response (better quality)
4. **Multiple models** - Can install many, but only use one at a time
5. **Model switching** - Just 1 command to switch between installed models
6. **Storage** - Each 7B model ≈ 4 GB (keep one at a time)

---

## 📚 Documentation Files

- **README.md** - Quick overview
- **API_USAGE.md** - Detailed API endpoints
- **MODEL_MANAGEMENT.md** - Complete model guide
- **MODEL_MANAGER_QUICKREF.md** - Fast command reference
- **ODYSSEUS_INTEGRATION.md** - Odysseus setup (step-by-step)
- **TOKEN_LIMIT_FIX.md** - How token limits work
- **DIRECTORY_STRUCTURE.md** - What files do what

---

## 🚀 Next Steps

1. **Start API**: `python npu_api_server.py`
2. **Test locally**: `curl http://127.0.0.1:5000/v1/health`
3. **Connect Odysseus** (or your UI of choice)
4. **Have fun!** Chat with your local NPU

---

## ❓ Questions?

Check the docs:
```bash
python model_manager.py list        # See available models
python model_manager.py info        # Current config
```

Or read:
- MODEL_MANAGER_QUICKREF.md (fastest way)
- MODEL_MANAGEMENT.md (detailed)
- API_USAGE.md (API reference)

---

**You're running local AI on your NPU. No internet. No cloud. No costs. Just pure local inference.** 🎉

Enjoy!
