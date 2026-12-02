@echo off
REM BeastNPU - API Server Startup Script with Odysseus & OpenUI Integration
REM Repository: https://github.com/harishrajoria/BeastNPU.git

setlocal enabledelayedexpansion

REM Calculate paths dynamically
set "SCRIPT_DIR=%~dp0"
set "SCRIPT_DIR=%SCRIPT_DIR:~0,-1%"
for %%A in ("%SCRIPT_DIR%") do set "PARENT_DIR=%%~dpA"
set "PARENT_DIR=%PARENT_DIR:~0,-1%"
set "ODYSSEUS_DIR=%PARENT_DIR%\odysseus"
set "OPENUI_DIR=%PARENT_DIR%\openui"

cls
echo.
echo ============================================================
echo   BeastNPU - Local LLM on Intel Core Ultra NPU
echo   OpenAI-Compatible API Server Launcher
echo ============================================================
echo.
echo Script Location: %SCRIPT_DIR%
echo Parent Location: %PARENT_DIR%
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
    echo Installing required packages...
    pip install flask flask-cors openvino openvino-genai transformers torch requests
    if errorlevel 1 (
        echo Error: Failed to install packages
        pause
        exit /b 1
    )
)

:ui_menu
cls
echo.
echo ============================================================
echo   SELECT UI INTERFACE
echo ============================================================
echo.
echo   [1] Odysseus Chat (Recommended)
echo   [2] Terminal Only (CLI Mode)
echo   [3] OpenUI Interface
echo.
set /p ui_choice="Select UI (1-3, default 1): "

if "!ui_choice!"=="" set ui_choice=1

if "!ui_choice!"=="1" (
    goto odysseus_start
) else if "!ui_choice!"=="2" (
    goto terminal_start
) else if "!ui_choice!"=="3" (
    goto openui_start
) else (
    echo Invalid choice
    timeout /t 2 >nul
    goto ui_menu
)

REM ============================================================
REM ODYSSEUS LAUNCH
REM ============================================================
:odysseus_start
cls
echo.
echo Starting BeastNPU with Odysseus Chat...
echo.

if exist "%ODYSSEUS_DIR%\launch-windows.ps1" (
    goto odysseus_launch
)
if exist "%ODYSSEUS_DIR%\odysseus\launch-windows.ps1" (
    goto odysseus_launch
)

echo Downloading Odysseus from GitHub...
if not exist "%ODYSSEUS_DIR%" mkdir "%ODYSSEUS_DIR%"

cd /d "%ODYSSEUS_DIR%"
git clone https://github.com/odysseus-dev/odysseus.git . 2>&1

if errorlevel 1 (
    echo Error: Failed to clone Odysseus
    echo Falling back to Terminal Mode...
    cd /d "%SCRIPT_DIR%"
    timeout /t 2 >nul
    goto terminal_start
)

if exist "requirements.txt" pip install -r requirements.txt >nul 2>&1
cd /d "%SCRIPT_DIR%"

:odysseus_launch
start "BeastNPU API Server" python npu_api_server.py
timeout /t 2 /nobreak >nul

if exist "%ODYSSEUS_DIR%\odysseus\launch-windows.ps1" (
    set "odysseus_path=%ODYSSEUS_DIR%\odysseus\launch-windows.ps1"
) else (
    set "odysseus_path=%ODYSSEUS_DIR%\launch-windows.ps1"
)

powershell -NoProfile -ExecutionPolicy Bypass -Command "& '!odysseus_path!' -Port 7000 -BindHost 127.0.0.1"
timeout /t 2 >nul
start http://127.0.0.1:7000
set UI_MODE=odysseus
goto interactive_menu

REM ============================================================
REM TERMINAL MODE LAUNCH
REM ============================================================
:terminal_start
cls
echo.
echo Starting BeastNPU API Server (Terminal Mode)...
echo.
echo   API: http://127.0.0.1:5000/v1
echo.

start "BeastNPU API Server" python npu_api_server.py
timeout /t 3 /nobreak >nul
echo [OK] BeastNPU API Server started!
echo.
set UI_MODE=terminal
goto interactive_menu

REM ============================================================
REM OPENUI LAUNCH
REM ============================================================
:openui_start
cls
echo.
echo Starting BeastNPU with OpenUI...
echo.

if exist "%OPENUI_DIR%\package.json" goto openui_launch
if exist "%OPENUI_DIR%\app.py" goto openui_launch

echo Downloading OpenUI from GitHub...
if exist "%OPENUI_DIR%" rmdir /s /q "%OPENUI_DIR%" 2>nul
mkdir "%OPENUI_DIR%"

cd /d "%OPENUI_DIR%"
git clone https://github.com/thesysdev/openui.git . 2>&1

if errorlevel 1 (
    echo.
    echo Error: OpenUI download failed
    echo Falling back to Terminal Mode...
    cd /d "%SCRIPT_DIR%"
    rmdir /s /q "%OPENUI_DIR%" 2>nul
    timeout /t 2 >nul
    goto terminal_start
)

:openui_launch
start "BeastNPU API Server" python npu_api_server.py
timeout /t 2 /nobreak >nul

cd /d "%OPENUI_DIR%"

if exist "package.json" (
    start "OpenUI Dev Server" cmd /k npm run dev
) else if exist "app.py" (
    start "OpenUI Server" cmd /k python app.py
) else if exist "ui\app.py" (
    cd ui
    start "OpenUI Server" cmd /k python app.py
) else (
    cd /d "%SCRIPT_DIR%"
    echo Error: OpenUI startup script not found
    timeout /t 2 >nul
    goto terminal_start
)

cd /d "%SCRIPT_DIR%"
timeout /t 5 >nul
start http://127.0.0.1:3000
set UI_MODE=openui
goto interactive_menu

REM ============================================================
REM INTERACTIVE MENU
REM ============================================================
:interactive_menu
cls
echo.
echo ============================================================
echo   BeastNPU - Interactive Control Panel
echo ============================================================
echo.
if "!UI_MODE!"=="odysseus" (
    echo   Mode: Odysseus Chat UI
    echo   Browser: http://127.0.0.1:7000
) else if "!UI_MODE!"=="openui" (
    echo   Mode: OpenUI Interface
    echo   Browser: http://127.0.0.1:3000
) else (
    echo   Mode: Terminal CLI
)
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
echo   [6] Open Browser
echo   [7] Show Server Status
echo   [8] Exit
echo.
set /p menu_choice="Enter your choice (1-8): "

if "!menu_choice!"=="1" goto test_health
if "!menu_choice!"=="2" goto list_models
if "!menu_choice!"=="3" goto switch_model
if "!menu_choice!"=="4" goto toggle_internet
if "!menu_choice!"=="5" goto view_guide
if "!menu_choice!"=="6" goto open_browser
if "!menu_choice!"=="7" goto server_status
if "!menu_choice!"=="8" goto exit_menu

echo Invalid choice
timeout /t 2 >nul
goto interactive_menu

:test_health
cls
echo Testing API Health...
python -c "import requests; r = requests.get('http://127.0.0.1:5000/v1/health'); print('[OK]' if r.status_code == 200 else '[ERROR]')" 2>nul || echo [ERROR]
timeout /t 3 >nul
goto interactive_menu

:list_models
cls
echo Available Models:
python -c "import requests, json; r = requests.get('http://127.0.0.1:5000/v1/models'); print(json.dumps(r.json(), indent=2))" 2>nul || echo [ERROR]
timeout /t 5 >nul
goto interactive_menu

:switch_model
cls
echo Run: python model_manager.py
timeout /t 2 >nul
goto interactive_menu

:toggle_internet
cls
echo Toggling Internet Mode...
python -c "import requests; r = requests.post('http://127.0.0.1:5000/v1/internet', json={'enabled': 'toggle'}); print(r.text)" 2>nul || echo [ERROR]
timeout /t 3 >nul
goto interactive_menu

:view_guide
cls
echo.
echo API Usage Examples:
echo.
echo 1. Health Check:
echo    curl http://127.0.0.1:5000/v1/health
echo.
echo 2. List Models:
echo    curl http://127.0.0.1:5000/v1/models
echo.
echo 3. Chat:
echo    curl -X POST http://127.0.0.1:5000/v1/chat/completions ^
echo      -H "Content-Type: application/json" ^
echo      -d "{\"model\": \"tinyllama-npu-int4\", \"messages\": [{\"role\": \"user\", \"content\": \"Hello\"}]}"
echo.
timeout /t 10 >nul
goto interactive_menu

:open_browser
cls
if "!UI_MODE!"=="odysseus" (
    start http://127.0.0.1:7000
) else if "!UI_MODE!"=="openui" (
    start http://127.0.0.1:3000
) else (
    echo API available at http://127.0.0.1:5000/v1
)
timeout /t 2 >nul
goto interactive_menu

:server_status
cls
echo Fetching Server Status...
python -c "import requests, json; r = requests.get('http://127.0.0.1:5000/v1/health'); data = r.json(); print(f'Status: {data.get(\"status\")}'); print(f'Model: {data.get(\"model\")}'); print(f'Internet: {data.get(\"internet_mode\")}')" 2>nul || echo [ERROR]
timeout /t 3 >nul
goto interactive_menu

:exit_menu
cls
echo.
echo Thank you for using BeastNPU!
echo.
echo Server is still running in background.
echo Close the BeastNPU API Server window to stop.
echo.
pause
exit /b 0
