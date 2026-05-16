@echo off
setlocal enabledelayedexpansion

:: 1. Create .venv in the current folder if it doesn't exist
if not exist ".venv" (
    echo [INFO] Creating virtual environment...
    python -m venv .venv
    if %ERRORLEVEL% neq 0 (
        echo [ERROR] Failed to create virtual environment. Ensure Python is installed and in your PATH.
        pause
        exit /b 1
    )
) else (
    echo [INFO] .venv already exists.
)

:: Activate the virtual environment
call .venv\Scripts\activate
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Failed to activate virtual environment.
    pause
    exit /b 1
)

:: 2. Check requirements and install them via pip
if exist "requirements.txt" (
    echo [INFO] Installing/Updating requirements via pip...
    pip install --upgrade pip
    pip install -r requirements.txt
) else (
    echo [WARNING] No requirements.txt found. Skipping pip installation.
)

:: Install playwright browser binaries
echo [INFO] Checking Playwright browser dependencies...
playwright install chromium

:: 3. Start main.py within the active environment
echo [INFO] Starting scanner...
python main.py

:: Keep window open if script exits
pause