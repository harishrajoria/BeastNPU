# 🔥 START.bat - Interactive CLI Guide

## Overview

**START.bat** is now an interactive launcher with a full control panel menu. After starting the NPU API server, you'll see an interactive menu with 8 options.

## How to Use

### 1. Launch START.bat
```bash
Double-click: START.bat
# Or from command line:
START.bat
```

### 2. Wait for Server to Start
```
════════════════════════════════════════════════════════════
   🔥 BeastNPU - Local LLM on Intel Core Ultra NPU
   OpenAI-Compatible API Server Launcher
════════════════════════════════════════════════════════════

Checking for required Python packages...
Starting BeastNPU API Server...
✅ BeastNPU API Server started successfully!
```

### 3. See Interactive Menu
```
════════════════════════════════════════════════════════════
   🔥 BeastNPU - Interactive Control Panel
════════════════════════════════════════════════════════════

   Server Status: ✅ RUNNING
   API: http://127.0.0.1:5000/v1
   Model: tinyllama-npu-int4

════════════════════════════════════════════════════════════
   OPTIONS:
════════════════════════════════════════════════════════════

   [1] Test API Health
   [2] Check Available Models
   [3] Switch Model
   [4] Toggle Internet Mode
   [5] View API Usage Guide
   [6] Open in Browser (Odysseus)
   [7] Show Server Status
   [8] Exit

════════════════════════════════════════════════════════════

Enter your choice (1-8):
```

## Menu Options Explained

### [1] Test API Health ✅
Tests if the API is running properly.

**What it does:**
- Sends health check request to `http://127.0.0.1:5000/v1/health`
- Shows `✅ API is healthy!` if successful
- Shows `❌ API error` if something's wrong

**When to use:**
- After starting the app
- If Odysseus Chat isn't connecting
- To verify the API is responding

---

### [2] Check Available Models 📚
Lists all installed models on your system.

**What it does:**
- Fetches models from API endpoint
- Shows model names and descriptions
- Displays which model is currently active

**When to use:**
- To see what models you have installed
- Before switching models

---

### [3] Switch Model 🔄
Launches the model manager to change which model is active.

**What it does:**
- Shows instructions to run `python model_manager.py`
- Allows you to switch between TinyLlama, Phi-2, Mistral 7B, etc.
- Downloads models if they're not installed

**When to use:**
- When you want to use a different model
- To download new models

**Example:**
```bash
python model_manager.py
# Then choose from menu:
# [1] Download & Install Model
# [2] Convert Model to INT4
# [3] Use Model
# [4] List Available Models
# [5] Exit
```

---

### [4] Toggle Internet Mode 🌐
Enable or disable web search capability.

**What it does:**
- Toggles internet mode on/off
- When ON: Model can search Wikipedia/DuckDuckGo for current info
- When OFF: Model uses only training knowledge

**When to use:**
- To enable web search for "latest", "news", "current" queries
- To disable web search for private/offline use

**Example queries that trigger web search:**
- "What are the latest AI news?"
- "Tell me today's weather forecast"
- "What happened this week in tech?"

---

### [5] View API Usage Guide 📖
Shows API examples and curl commands.

**What it does:**
- Displays 5 API endpoint examples
- Shows curl command syntax
- Explains health check, models, chat endpoints

**When to use:**
- Learning how to use the API
- Building integrations

**Examples shown:**
```bash
# Health check
curl http://127.0.0.1:5000/v1/health

# List models
curl http://127.0.0.1:5000/v1/models

# Chat completion
curl -X POST http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"tinyllama-npu-int4\", \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]}"

# Check internet mode
curl http://127.0.0.1:5000/v1/internet

# Toggle internet mode
curl -X POST http://127.0.0.1:5000/v1/internet -d "{\"enabled\": false}"
```

---

### [6] Open in Browser (Odysseus) 🌐
Launches Odysseus Chat UI automatically.

**What it does:**
- Opens `http://127.0.0.1:7000` in default browser
- Connects to your running BeastNPU API
- Ready to chat with the model

**When to use:**
- When you want to chat with the model
- Beautiful UI for conversations

**Prerequisite:**
- Odysseus Chat must be running separately
- Or configure any other web UI to point to `http://127.0.0.1:5000/v1`

---

### [7] Show Server Status 📊
Displays current server health information.

**What it does:**
- Fetches real-time server status
- Shows active model
- Shows internet mode state

**When to use:**
- To check if server is healthy
- To verify which model is active
- Troubleshooting issues

**Output example:**
```
Fetching Server Status...

Status: running
Model: tinyllama-npu-int4
Internet Mode: enabled
```

---

### [8] Exit 🚪
Closes the menu but keeps the server running.

**What it does:**
- Closes the interactive menu
- API server stays running in background
- Shows thank you message

**When to use:**
- When you're done with menu
- Server will keep running for Odysseus or API calls

**To stop the server:**
1. Exit the menu (option 8)
2. Close the "BeastNPU API Server" window (the black terminal)

---

## Workflow Examples

### Example 1: Quick Chat Session
```
1. Run START.bat
2. Wait for menu
3. Press [6] to open Odysseus Chat
4. Chat with TinyLlama model
5. Close browser when done
6. Press [8] to exit menu
7. Close server window
```

### Example 2: Test & Debug
```
1. Run START.bat
2. Press [1] to test API health
3. Press [7] to show server status
4. Press [2] to check available models
5. If needed, press [3] to switch model
6. Press [8] to exit
```

### Example 3: Enable Web Search
```
1. Run START.bat
2. Press [4] to toggle internet mode (enable it)
3. Press [7] to verify status shows "internet_mode: enabled"
4. Open Odysseus and ask: "What's the latest news in AI?"
5. Model will search and provide current information
```

### Example 4: API Development
```
1. Run START.bat
2. Press [5] to view API usage guide
3. Copy curl examples
4. Test API in terminal or Postman
5. Build your integration
6. Press [8] to exit menu
```

---

## Troubleshooting

### Menu doesn't appear
**Problem:** START.bat runs but menu doesn't show
**Solution:** 
- Wait 5 seconds for server to start
- Python might be installing packages first time
- Check if Python 3.10+ is installed

### "Invalid choice" error
**Problem:** Menu shows "Invalid choice" after selecting
**Solution:**
- Make sure to enter 1-8
- Press Enter after typing
- Try again

### "Could not reach API" error
**Problem:** API health check fails
**Solution:**
- Server might still be starting (wait 5 seconds)
- Python packages not installed (check console)
- Port 5000 might be in use by another app
- Restart: Close START.bat and try again

### Model switching fails
**Problem:** Option [3] doesn't switch model
**Solution:**
- Run directly: `python model_manager.py`
- Menu just shows instructions
- Use the interactive model manager tool

### Browser doesn't open
**Problem:** Option [6] doesn't open Odysseus
**Solution:**
- Odysseus might not be running
- Start Odysseus separately at `http://127.0.0.1:7000`
- Or configure different UI to use `http://127.0.0.1:5000/v1`

---

## Technical Details

### Server Architecture
- **Main server:** Runs in separate window (keeps menu responsive)
- **API port:** 5000 (OpenAI-compatible)
- **Health endpoint:** `http://127.0.0.1:5000/v1/health`
- **Chat endpoint:** `http://127.0.0.1:5000/v1/chat/completions`

### Menu Features
- **Menu persists:** Stays open after each option
- **Clear view:** Menu refreshes after each action
- **Non-blocking:** Server runs independently
- **Easy exit:** Press 8 to close menu, server keeps running

### Python Requirements
- Python 3.10 or higher
- Flask (HTTP server)
- OpenVINO (NPU support)
- Transformers (model management)

### Dependencies Auto-Install
First time you run START.bat:
```bash
pip install flask flask-cors openvino openvino-genai transformers torch requests
```

---

## Advanced: Custom Integration

### Using BeastNPU API in Your App

**Python:**
```python
import requests

response = requests.post('http://127.0.0.1:5000/v1/chat/completions', json={
    'model': 'tinyllama-npu-int4',
    'messages': [{'role': 'user', 'content': 'Hello, how are you?'}]
})
print(response.json()['choices'][0]['message']['content'])
```

**JavaScript:**
```javascript
fetch('http://127.0.0.1:5000/v1/chat/completions', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'tinyllama-npu-int4',
    messages: [{ role: 'user', content: 'Hello!' }]
  })
}).then(r => r.json()).then(data => console.log(data.choices[0].message.content));
```

**cURL:**
```bash
curl -X POST http://127.0.0.1:5000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"tinyllama-npu-int4","messages":[{"role":"user","content":"Hello"}]}'
```

---

## ✨ Summary

**START.bat** is your all-in-one launcher for BeastNPU:
- 🚀 Starts the API automatically
- 🎯 Provides easy menu navigation
- 🔍 Includes health checks and status
- 🌐 Integrates with Odysseus Chat
- 📖 Shows API examples
- ⚡ Professional, user-friendly interface

Enjoy using BeastNPU! 🔥
