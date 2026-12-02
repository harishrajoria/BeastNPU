# 🔥 BeastNPU - Unleash Your Intel Core Ultra NPU

<div align="center">

![BeastNPU](https://img.shields.io/badge/BeastNPU-v1.0-brightgreen?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![NPU](https://img.shields.io/badge/Intel-Core%20Ultra%20NPU-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge)

**Run powerful local LLMs on your Intel Core Ultra NPU with OpenAI-compatible API, automatic web search, and beautiful UI.**

[Quick Start](#-quick-start) • [Features](#-features) • [Documentation](#-documentation) • [Models](#-available-models) • [FAQ](#-faq)

</div>

---

## ✨ Why BeastNPU?

🚀 **Local First** - Everything runs on your machine. No cloud. No telemetry. No subscriptions.  
⚡ **Lightning Fast** - 2-5 second responses with tiny models, optimized for Intel Core Ultra NPU.  
🔗 **OpenAI Compatible** - Use any OpenAI client library or UI without modification.  
🌐 **Internet Ready** - Automatic web search (Wikipedia, DuckDuckGo) for real-time info.  
🎨 **Beautiful UI** - Works with Odysseus Chat, OpenUI, and any OpenAI-compatible interface.  
📦 **Zero Setup** - Just download and run! Model auto-downloads on first use.  
🔒 **Private & Secure** - 100% local inference, no data leaves your computer.

---

## 🚀 Quick Start

### 1️⃣ Installation (1 minute)

```bash
# Clone or download BeastNPU
git clone https://github.com/harishrajoria/BeastNPU
cd BeastNPU

# Install dependencies
pip install -r requirements.txt

# Download first model (auto-downloads on first run)
python model_manager.py
# Choose option [2] to download TinyLlama model

# Start the API server
python npu_api_server.py
```

**That's it!** API is running at `http://127.0.0.1:5000/v1`

### 2️⃣ Chat via API

```bash
curl http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "tinyllama-npu-int4",
    "messages": [{"role": "user", "content": "What is 2+2?"}]
  }'
```

### 3️⃣ Chat via UI (Odysseus)

Open: **http://127.0.0.1:7000**  
Select Model: **tinyllama-npu-int4**  
Start Chatting! 🎉

---

## ✨ Features

| Feature | Details |
|---------|---------|
| 🧠 **Local Inference** | Intel Core Ultra NPU (not GPU, not cloud) |
| 📡 **OpenAI Compatible API** | Drop-in replacement for OpenAI API |
| 🚀 **Fast Responses** | 2-5s for small models on NPU |
| 🌐 **Auto Web Search** | Wikipedia + DuckDuckGo integration |
| 🎨 **Beautiful UI** | Works with Odysseus Chat, OpenUI, Gradio |
| 🤖 **5+ Models** | TinyLlama, Phi-2, Mistral, Neural-Chat, OpenChat |
| 🔄 **Easy Model Switching** | CLI tool for downloading/switching models |
| 🔒 **Private** | No cloud, no telemetry, 100% local |
| ⚙️ **Zero Config** | Pre-configured and ready to use |
| 🐍 **Python SDK** | Full OpenAI Python library support |

---

## 📋 Requirements

✅ **CPU**: Intel Core Ultra processor (Meteor Lake or newer)  
✅ **RAM**: 4 GB minimum (8 GB recommended)  
✅ **Storage**: 2 GB free for model downloads  
✅ **Python**: 3.10 or higher  
✅ **OS**: Windows 10/11  

> **Note**: Requires Intel Core Ultra NPU. Not compatible with older Intel/AMD processors.

---

## 📦 What's Included

```
BeastNPU/
├── npu_api_server.py           # OpenAI-compatible API server
├── model_manager.py             # Download & manage models
├── web_search_module.py         # Internet search integration
├── run_npu_genai.py            # Terminal chat interface
└── START.bat                    # Windows launcher with menu
├── tinyllama-npu-int4/         # Model files (auto-downloaded on first run)
├── README.md                   # This file
├── SETUP_GUIDE.md              # Complete setup guide
├── API_USAGE.md                # API documentation
└── LICENSE                     # MIT License
```

---

## 🌐 Web Search (Automatic)

Models automatically search the web for real-time information:

```bash
# Check if web search is enabled
curl http://127.0.0.1:5000/v1/internet

# Toggle web search
curl -X POST http://127.0.0.1:5000/v1/internet \
  -d '{"enabled": false}'
```

**When to use**:
- ✅ "What's the latest news?" → Searches web
- ✅ "Who won World Cup 2024?" → Searches web
- ❌ "What is 2+2?" → Uses training data (no search needed)

---

## 🤖 Available Models

| Model | Size | Speed | Quality | Download |
|-------|------|-------|---------|----------|
| **TinyLlama 1.1B** ⭐ | 0.6 GB | 2-5s | Good | Auto-downloads |
| **Phi-2 2.7B** | 1.6 GB | 3-7s | Better | `python model_manager.py download phi-2` |
| **Mistral 7B** | 4.2 GB | 5-10s | Best | `python model_manager.py download mistral-7b` |
| **Neural-Chat 7B** | 4 GB | 5-10s | Intel Optimized | `python model_manager.py download neural-chat` |
| **OpenChat 3.5** | 4 GB | 5-10s | Alternative | `python model_manager.py download openchat-3.5` |

**Switch models**:
```bash
python model_manager.py set ./mistral-7b-npu-int4
python npu_api_server.py
```

---

## 🔗 Integration Examples

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="x",
    base_url="http://127.0.0.1:5000/v1"
)

response = client.chat.completions.create(
    model="tinyllama-npu-int4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Tell me about Python"}
    ]
)

print(response.choices[0].message.content)
```

### JavaScript

```javascript
const OpenAI = require("openai");

const client = new OpenAI({
  apiKey: "x",
  baseURL: "http://127.0.0.1:5000/v1"
});

const response = await client.chat.completions.create({
  model: "tinyllama-npu-int4",
  messages: [
    { role: "user", content: "Hello!" }
  ]
});

console.log(response.choices[0].message.content);
```

### cURL

```bash
curl -X POST http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "tinyllama-npu-int4",
    "messages": [
      {"role": "user", "content": "What is AI?"}
    ],
    "max_tokens": 100
  }'
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **[SETUP_GUIDE.md](SETUP_GUIDE.md)** | Complete installation, configuration, and troubleshooting |
| **[API_USAGE.md](API_USAGE.md)** | All API endpoints, request/response formats |
| **[LICENSE](LICENSE)** | MIT License terms |

---

## 🎯 Troubleshooting

| Problem | Solution |
|---------|----------|
| **API not responding** | Make sure `python npu_api_server.py` is running |
| **"No NPU detected"** | Requires Intel Core Ultra (Meteor Lake). Check processor. |
| **Slow first response** | Normal! Model compiles on first run. 2nd+ requests are fast. |
| **Model not responding** | Restart server: `python npu_api_server.py` |
| **Need faster responses?** | Disable web search: Set `INTERNET_MODE = False` |

For more help, see [SETUP_GUIDE.md](SETUP_GUIDE.md#troubleshooting).

---

## 💡 Tips & Tricks

🚀 **Fastest Setup**:  
```bash
python npu_api_server.py  # 1 command, ready to go
```

📱 **Use with Odysseus Chat**:  
Open http://127.0.0.1:7000, select tinyllama-npu-int4, chat!

🔄 **Switch Models Quickly**:  
```bash
python model_manager.py set ./mistral-7b-npu-int4
python npu_api_server.py
```

🌐 **Enable/Disable Web Search**:  
```bash
# Check status
curl http://127.0.0.1:5000/v1/internet

# Disable (for faster responses)
curl -X POST http://127.0.0.1:5000/v1/internet -d '{"enabled": false}'
```

---

## 🔐 Privacy & Security

✅ **100% Local** - Everything runs on your machine  
✅ **No Cloud** - No data sent anywhere  
✅ **No Telemetry** - No tracking, no analytics  
✅ **No Subscriptions** - Free and always will be  
✅ **Open Source** - Fully transparent code (MIT License)  

---

## 🤝 Contributing

We welcome contributions! Found a bug? Have an idea? Here's how:

1. **Report issues**: Open a GitHub issue
2. **Suggest features**: Create a discussion or issue
3. **Submit fixes**: Create a pull request with your changes

See [CONTRIBUTORS.md](CONTRIBUTORS.md) for the list of contributors and acknowledgments.

---

## 👥 Contributors

| Contributor | Role | Contributions |
|-----------|------|---|
| **Harish Kumar** | Founder & Lead Developer | Core API, NPU integration, Web search, UI setup |
| **Community** | Contributors | Feedback, bug reports, feature suggestions |

**Want to be listed here?** Contribute to the project! See [CONTRIBUTORS.md](CONTRIBUTORS.md).

---

## 📊 Performance

| Task | Time | Notes |
|------|------|-------|
| **Small query (no search)** | 2-5s | TinyLlama 1.1B |
| **Small query (with search)** | 4-10s | Includes web search time |
| **Large model query** | 5-10s | Mistral 7B |
| **Model compilation (first run)** | 10-30s | Cached after first use |

---

## 🎓 Use Cases

✅ **Local AI Chatbot** - Private, no subscriptions  
✅ **Development** - Test AI features locally  
✅ **Privacy-First** - Keep data on your machine  
✅ **Offline Mode** - Works without internet  
✅ **Education** - Learn how LLMs work  
✅ **Business** - Deploy AI without cloud costs  

---

## ❓ FAQ

**Q: Do I need an internet connection?**  
A: No, everything runs locally. Web search is optional and uses your internet only when needed.

**Q: Can I use this offline?**  
A: Yes! Disable web search for complete offline mode.

**Q: Does this work with OpenAI tools?**  
A: Yes! It's OpenAI-compatible, so any tool that works with OpenAI API works with BeastNPU.

**Q: How fast are responses?**  
A: 2-5 seconds for small models, 5-10s for large models. First response slower (model compilation).

**Q: Can I use multiple models?**  
A: Yes, download multiple models. Only one active at a time (use `model_manager.py` to switch).

**Q: Is it really free?**  
A: Yes! 100% free, open source, MIT licensed.

**Q: What about data privacy?**  
A: Completely private. Everything stays on your machine. No cloud, no tracking.

---

## 📄 License

BeastNPU is released under the **MIT License** - free for personal and commercial use.

See [LICENSE](LICENSE) for details.

---

## 🚀 Get Started Now

```bash
# Download BeastNPU
git clone https://github.com/harishrajoria/BeastNPU
cd BeastNPU

# Start the server
python npu_api_server.py

# Open in browser
http://127.0.0.1:7000
```

**Ready to unleash the beast?** 🔥

---

<div align="center">

**[⬆ Back to Top](#-beastnpu---unleash-your-intel-core-ultra-npu)**

Made with ❤️ for Intel Core Ultra users

</div>
