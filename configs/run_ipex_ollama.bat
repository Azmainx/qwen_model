@echo off
REM Batch script to run IPEX-accelerated Ollama with GPU support
REM This is an alternative to the PowerShell script for Windows users

setlocal enabledelayedexpansion

REM Configuration
set IPEX_PATH=C:\ollama-ipex-llm-2.3.0b20250725-win
set MODELS_PATH=C:\Users\user\.ollama\models
set OLLAMA_HOST=0.0.0.0:11434
set OLLAMA_KEEP_ALIVE=10m

REM Verify IPEX installation exists
if not exist "%IPEX_PATH%" (
    echo ERROR: IPEX installation not found at %IPEX_PATH%
    pause
    exit /b 1
)

if not exist "%MODELS_PATH%" (
    echo ERROR: Models directory not found at %MODELS_PATH%
    pause
    exit /b 1
)

cls
echo =========================================
echo IPEX-Accelerated Ollama Server Launcher
echo =========================================
echo.
echo Configuration:
echo   IPEX Path:    %IPEX_PATH%
echo   Models Path:  %MODELS_PATH%
echo   Host:         %OLLAMA_HOST%
echo   Keep Alive:   %OLLAMA_KEEP_ALIVE%
echo.

REM Set environment variables
set OLLAMA_HOST=%OLLAMA_HOST%
set OLLAMA_MODELS=%MODELS_PATH%
set OLLAMA_KEEP_ALIVE=%OLLAMA_KEEP_ALIVE%

echo Setting environment variables...
echo   OLLAMA_HOST = %OLLAMA_HOST%
echo   OLLAMA_MODELS = %OLLAMA_MODELS%
echo   OLLAMA_KEEP_ALIVE = %OLLAMA_KEEP_ALIVE%
echo.

REM Navigate to IPEX installation
pushd "%IPEX_PATH%"

echo Starting IPEX-accelerated Ollama server...
echo Listening on: http://%OLLAMA_HOST%
echo Press Ctrl+C to stop the server
echo.

REM Run Ollama
if exist "ollama.exe" (
    ollama.exe serve
) else if exist "bin\ollama.exe" (
    bin\ollama.exe serve
) else (
    echo ERROR: ollama.exe not found in IPEX directory
    popd
    pause
    exit /b 1
)

popd
