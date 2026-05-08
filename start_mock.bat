@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

cd /d "%~dp0"

title rag-agent-ai-v2 (MOCK MODE)

echo [INFO] Starting rag-agent-ai-v2 in MOCK mode...

if exist ".venv\Scripts\activate.bat" (
    echo [INFO] Using virtual environment: .venv
    call ".venv\Scripts\activate.bat" >nul 2>nul
) else if exist "venv\Scripts\activate.bat" (
    echo [INFO] Using virtual environment: venv
    call "venv\Scripts\activate.bat" >nul 2>nul
) else (
    echo [WARN] No virtual environment found. Using system Python.
)

echo [INFO] Copying .env.mock to .env for mock mode...
copy .env.mock .env >nul

echo [INFO] Server: http://127.0.0.1:8001
echo [INFO] Press Ctrl+C to stop.
echo.

python -X utf8 -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload --log-level warning

if errorlevel 1 (
    echo.
    echo [ERROR] Service exited with error.
    pause
) else (
    echo.
    echo [INFO] Service stopped.
    pause
)

endlocal
