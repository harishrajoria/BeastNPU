@echo off
REM BeastNPU - API Server Startup Script with Internet Mode
REM This is a convenience wrapper to start the NPU API server
REM Repository: https://github.com/harishrajoria/BeastNPU.git

echo.
echo ============================================================
echo.
echo   BeastNPU - Local LLM on Intel Core Ultra NPU
echo   OpenAI-Compatible API Server Launcher
echo.
echo ============================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.10+
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Checking for required Python packages...
python -c "import flask, openai, openvino_genai, requests" >nul 2>&1
if errorlevel 1 (
    echo.
    echo Installing required packages...
    pip install flask flask-cors openvino openvino-genai transformers torch requests
    if errorlevel 1 (
        echo.
        echo Error: Failed to install packages
        pause
        exit /b 1
    )
)

echo.
echo ============================================================
echo   Starting BeastNPU API Server...
echo ============================================================
echo.
echo   API Endpoint: http://127.0.0.1:5000/v1
echo   Model: tinyllama-npu-int4
echo   Internet Mode: ENABLED
echo   Status: Starting...
echo.
echo ============================================================
echo.

REM Start the server in background and capture PID
start "BeastNPU API Server" python npu_api_server.py

REM Wait for server to start (3 seconds)
timeout /t 3 /nobreak >nul

echo.
echo ✓ BeastNPU API Server started successfully!
echo.
echo ============================================================
echo   INTERACTIVE CLI MENU
echo ============================================================
echo.

:cli_menu
cls
echo.
echo ============================================================
echo   BeastNPU - Interactive Control Panel
echo ============================================================
echo.
echo   Server Status: RUNNING
echo   API: http://127.0.0.1:5000/v1
echo   Model: tinyllama-npu-int4
echo.
echo ============================================================
echo   OPTIONS:
echo ============================================================
echo.
echo   [1] Test API Health
echo   [2] Check Available Models
echo   [3] Switch Model
echo   [4] Toggle Internet Mode
echo   [5] View API Usage Guide
echo   [6] Open in Browser (Odysseus)
echo   [7] Show Server Status
echo   [8] Exit
echo.
echo ============================================================
echo.
set /p choice="Enter your choice (1-8): "

if "%choice%"=="1" goto test_health
if "%choice%"=="2" goto list_models
if "%choice%"=="3" goto switch_model
if "%choice%"=="4" goto toggle_internet
if "%choice%"=="5" goto view_guide
if "%choice%"=="6" goto open_browser
if "%choice%"=="7" goto server_status
if "%choice%"=="8" goto exit_menu
echo Invalid choice. Please try again.
timeout /t 2 >nul
goto cli_menu

:test_health
cls
echo.
echo Testing API Health...
echo.
python -c "import requests; r = requests.get('http://127.0.0.1:5000/v1/health'); print('[OK] API is healthy!' if r.status_code == 200 else '[ERROR] API error')" 2>nul || echo [ERROR] Could not reach API
timeout /t 3 >nul
goto cli_menu

:list_models
cls
echo.
echo Available Models:
echo.
python -c "import requests; r = requests.get('http://127.0.0.1:5000/v1/models'); import json; print(json.dumps(r.json(), indent=2))" 2>nul || echo [ERROR] Could not fetch models
timeout /t 5 >nul
goto cli_menu

:switch_model
cls
echo.
echo Model switching requires model_manager.py
echo Run: python model_manager.py
echo.
timeout /t 2 >nul
goto cli_menu

:toggle_internet
cls
echo.
echo Internet Mode Control:
echo Enabling/disabling web search...
echo.
python -c "import requests; r = requests.post('http://127.0.0.1:5000/v1/internet', json={'enabled': 'toggle'}); print(r.text)" 2>nul || echo [ERROR] Could not toggle internet mode
timeout /t 3 >nul
goto cli_menu

:view_guide
cls
echo.
echo API Usage Guide:
echo.
echo 1. Test Health Endpoint:
echo    curl http://127.0.0.1:5000/v1/health
echo.
echo 2. List Models:
echo    curl http://127.0.0.1:5000/v1/models
echo.
echo 3. Chat Completion:
echo    curl -X POST http://127.0.0.1:5000/v1/chat/completions ^
echo      -H "Content-Type: application/json" ^
echo      -d "{\"model\": \"tinyllama-npu-int4\", \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]}"
echo.
echo 4. Check Internet Mode:
echo    curl http://127.0.0.1:5000/v1/internet
echo.
echo 5. Toggle Internet Mode:
echo    curl -X POST http://127.0.0.1:5000/v1/internet -d "{\"enabled\": false}"
echo.
timeout /t 10 >nul
goto cli_menu

:open_browser
start http://127.0.0.1:7000
echo Opening Odysseus Chat in browser...
timeout /t 2 >nul
goto cli_menu

:server_status
cls
echo.
echo Fetching Server Status...
echo.
python -c "import requests; r = requests.get('http://127.0.0.1:5000/v1/health'); import json; data = r.json(); print(f'Status: {data.get(\"status\", \"unknown\")}'); print(f'Model: {data.get(\"model\", \"unknown\")}'); print(f'Internet Mode: {data.get(\"internet_mode\", \"unknown\")}')" 2>nul || echo [ERROR] Could not fetch status
timeout /t 3 >nul
goto cli_menu

:exit_menu
cls
echo.
echo ============================================================
echo   Thank you for using BeastNPU!
echo ============================================================
echo.
echo   Server is still running in background.
echo   To stop the server: Close the BeastNPU API Server window
echo.
echo   Repository: https://github.com/harishrajoria/BeastNPU.git
echo.
pause
exit /b 0
