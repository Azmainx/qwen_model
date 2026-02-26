@echo off
REM Batch script to set up development environment

setlocal enabledelayedexpansion

cls
echo ========================================
echo Ollama Project Setup Script
echo ========================================
echo.

REM Get script directory
cd /d "%~dp0"
set SCRIPT_DIR=%cd%

REM Configuration
set PYTHON=C:\Program Files\Python312\python.exe
set VENV_NAME=.venv
set VENV_PATH=%SCRIPT_DIR%\%VENV_NAME%

REM Step 1: Check Python
echo 1. Checking Python Installation...
if exist "%PYTHON%" (
    for /f "tokens=*" %%i in ('"%PYTHON%" --version') do set PY_VERSION=%%i
    echo.  [OK] Found: !PY_VERSION!
) else (
    echo.  [ERROR] Python not found at: %PYTHON%
    echo.  Please install Python 3.9+ from: https://www.python.org
    pause
    exit /b 1
)

REM Step 2: Create Virtual Environment
echo.
echo 2. Creating Virtual Environment...
if exist "%VENV_PATH%" (
    echo.  [OK] Virtual environment already exists
) else (
    "%PYTHON%" -m venv "%VENV_NAME%"
    if !errorlevel! equ 0 (
        echo.  [OK] Virtual environment created
    ) else (
        echo.  [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Step 3: Activate Virtual Environment
echo.
echo 3. Activating Virtual Environment...
call "%VENV_PATH%\Scripts\activate.bat"
if !errorlevel! equ 0 (
    echo.  [OK] Virtual environment activated
) else (
    echo.  [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Step 4: Install Dependencies
echo.
echo 4. Installing Python Dependencies...
if exist "requirements.txt" (
    pip install -r requirements.txt --quiet
    if !errorlevel! equ 0 (
        echo.  [OK] Dependencies installed
    ) else (
        echo.  [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
) else (
    echo.  [ERROR] requirements.txt not found
    pause
    exit /b 1
)

REM Step 5: Verify IPEX Installation
echo.
echo 5. Verifying IPEX Installation...
if exist "C:\ollama-ipex-llm-2.3.0b20250725-win" (
    echo.  [OK] IPEX installation found
    echo.      Path: C:\ollama-ipex-llm-2.3.0b20250725-win
) else (
    echo.  [WARNING] IPEX not found at: C:\ollama-ipex-llm-2.3.0b20250725-win
    echo.  Update the path in configs\run_ipex_ollama.bat
)

REM Step 6: Verify Models Directory
echo.
echo 6. Verifying Models Directory...
if exist "C:\Users\user\.ollama\models" (
    echo.  [OK] Models directory found
    echo.      Path: C:\Users\user\.ollama\models
) else (
    echo.  [WARNING] Models directory not found
    echo.  Models will be downloaded when needed: ollama pull ^<model^>
)

REM Summary
echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo.
echo 1. Start Ollama Server (in NEW terminal):
echo.   .\configs\run_ipex_ollama.bat
echo.
echo 2. Start FastAPI Server (in ANOTHER NEW terminal):
echo.   .\%VENV_NAME%\Scripts\activate.bat
echo.   python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
echo.
echo 3. Test Integration:
echo.   python test_integration.py
echo.
echo 4. Run Experiments:
echo.   jupyter notebook experiments/context_engineering.ipynb
echo.
echo 5. Run Benchmarks:
echo.   python tests/benchmark.py
echo.
echo Documentation:
echo.   - README.md - Project overview
echo.   - IPEX_INTEGRATION_GUIDE.md - IPEX setup details
echo.
pause
