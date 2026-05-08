@echo off
setlocal
chcp 65001 >nul

cd /d "%~dp0"

echo [INFO] Installing dependencies for rag-agent-ai-v2...

if exist ".venv\Scripts\activate.bat" (
    echo [INFO] Using virtual environment: .venv
    call ".venv\Scripts\activate.bat"
) else if exist "venv\Scripts\activate.bat" (
    echo [INFO] Using virtual environment: venv
    call "venv\Scripts\activate.bat"
) else (
    echo [WARN] No virtual environment found.
    echo [INFO] Creating .venv...
    python -m venv .venv
    call ".venv\Scripts\activate.bat"
)

pip install -r requirements.txt

echo.
echo [INFO] Installation complete.
pause

endlocal
