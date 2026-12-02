# BeastNPU - Quick Reference

## 🚀 START HERE

```bash
START.bat
```

**Then select:**
- `1` = Odysseus Chat (Full UI - Recommended)
- `2` = Terminal Only (CLI Mode)
- `3` = OpenUI Interface (Modern UI)

---

## 📊 What You Get

| Component | Port | URL |
|-----------|------|-----|
| **BeastNPU API** | 5000 | http://127.0.0.1:5000/v1 |
| **Odysseus** | 7000 | http://127.0.0.1:7000 |
| **OpenUI** | 3000 | http://127.0.0.1:3000 |

---

## 🔧 Key Files

| File | Purpose |
|------|---------|
| **START.bat** | Main launcher (UI selector + auto-setup) |
| **odysseus_integration.py** | Odysseus management |
| **openui_integration.py** | OpenUI management |
| **npu_api_server.py** | API server |
| **model_manager.py** | Switch/manage models |
| **web_search_module.py** | Internet mode (web search) |

---

## 📚 Guides

- **UI_SETUP_GUIDE.md** - Complete UI integration guide
- **SETUP_COMPLETE.md** - Full setup overview
- **API_USAGE.md** - API endpoint examples
- **SETUP_GUIDE.md** - Initial setup instructions

---

## ⚡ Common Commands

### Check Status
```bash
python odysseus_integration.py status
python openui_integration.py status
```

### Manual Setup (if auto-setup fails)
```bash
python odysseus_integration.py setup
python openui_integration.py setup
```

### Model Management
```bash
python model_manager.py list
python model_manager.py set neural-chat-npu-int4
```

### API Health Check
```bash
curl http://127.0.0.1:5000/v1/health
```

---

## 🎯 First Time Setup

1. Run `START.bat`
2. Select UI option (1, 2, or 3)
3. Wait for dependencies to install
4. Browser opens automatically
5. Start chatting!

**Setup time:** 5-15 minutes (first run only)

---

## 🔄 Subsequent Runs

Just run `START.bat` again!

**Startup time:** <1 minute

---

## 🐛 Troubleshooting

**"Git not found"** → Install from https://git-scm.com  
**"npm not found"** → Install Node.js from https://nodejs.org  
**"Port in use"** → Close other services or change port  
**"UI won't load"** → Wait 10-30s or restart from menu (option 8)  

---

## 📱 Available Models

- `tinyllama-npu-int4` (default, 0.6 GB)
- `neural-chat-npu-int4` (4 GB, recommended)
- `phi-npu-int4` (1.6 GB)

**Switch via:**
- Odysseus UI → Settings
- CLI menu → Option 3
- Command: `python model_manager.py set <model>`

---

## 🌐 API Usage

### Chat
```bash
curl -X POST http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "tinyllama-npu-int4",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### List Models
```bash
curl http://127.0.0.1:5000/v1/models
```

### Internet Mode
```bash
# Toggle
curl -X POST http://127.0.0.1:5000/v1/internet \
  -d '{"enabled": true}'

# Check status
curl http://127.0.0.1:5000/v1/internet
```

---

## ✨ Features

✅ **Local LLM Inference** - Run models on Intel Core Ultra NPU  
✅ **Multiple UIs** - Odysseus, OpenUI, or CLI  
✅ **Auto-Setup** - Download & install on first run  
✅ **OpenAI API** - Compatible with standard clients  
✅ **Internet Mode** - Web search integration  
✅ **Model Switching** - Easy model management  
✅ **Chat History** - Persistent conversations  
✅ **Real-time Streaming** - Live response updates  

---

## 📞 Support

- **GitHub:** https://github.com/harishrajoria/BeastNPU
- **Issues:** Report on GitHub
- **Documentation:** See MD files in directory

---

## 🎓 Learning Resources

- OpenAI API Docs: https://platform.openai.com/docs
- Odysseus: https://github.com/odysseus-dev/odysseus
- OpenUI: https://github.com/thesysdev/openui
- Intel OpenVINO: https://github.com/openvinotoolkit

---

## 💡 Tips

- **First run takes longer** (auto-setup + compilation)
- **Use Odysseus** for best experience
- **Terminal mode** for headless systems
- **API** always available on port 5000
- **Multiple UIs** can run together
- **Close from menu** (option 8) or just close windows

---

**🚀 Ready to run? Type: `START.bat`**
