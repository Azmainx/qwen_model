# PowerShell script to run IPEX-accelerated Ollama with GPU support
# This script starts the Ollama server with IPEX optimizations

# Configuration
$IPEX_PATH = "C:\ollama-ipex-llm-2.3.0b20250725-win"
$MODELS_PATH = "C:\Users\user\.ollama\models"
$OLLAMA_HOST = "0.0.0.0:11434"
$OLLAMA_KEEP_ALIVE = "10m"

# Verify IPEX installation exists
if (-not (Test-Path $IPEX_PATH)) {
    Write-Host "ERROR: IPEX installation not found at $IPEX_PATH" -ForegroundColor Red
    exit 1
}

if (-not (Test-Path $MODELS_PATH)) {
    Write-Host "ERROR: Models directory not found at $MODELS_PATH" -ForegroundColor Red
    exit 1
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "IPEX-Accelerated Ollama Server Launcher" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Configuration:" -ForegroundColor Yellow
Write-Host "  IPEX Path:    $IPEX_PATH"
Write-Host "  Models Path:  $MODELS_PATH"
Write-Host "  Host:         $OLLAMA_HOST"
Write-Host "  Keep Alive:   $OLLAMA_KEEP_ALIVE"
Write-Host ""

# Set environment variables
$env:OLLAMA_HOST = $OLLAMA_HOST
$env:OLLAMA_MODELS = $MODELS_PATH
$env:OLLAMA_KEEP_ALIVE = $OLLAMA_KEEP_ALIVE

# GPU Configuration for Intel Arc (adjust if needed)
# For NVIDIA: Set CUDA_VISIBLE_DEVICES
# For AMD: Set HIP_VISIBLE_DEVICES
# For Intel Arc: Set GPU ID

Write-Host "Setting environment variables..." -ForegroundColor Green
Write-Host "  OLLAMA_HOST = $env:OLLAMA_HOST"
Write-Host "  OLLAMA_MODELS = $env:OLLAMA_MODELS"
Write-Host "  OLLAMA_KEEP_ALIVE = $env:OLLAMA_KEEP_ALIVE"
Write-Host ""

# Navigate to IPEX installation
Push-Location $IPEX_PATH

Write-Host "Starting IPEX-accelerated Ollama server..." -ForegroundColor Green
Write-Host "Listening on: http://$OLLAMA_HOST" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Run Ollama with IPEX
try {
    # Execute the main Ollama executable
    if (Test-Path "ollama.exe") {
        & .\ollama.exe serve
    } elseif (Test-Path "bin\ollama.exe") {
        & .\bin\ollama.exe serve
    } else {
        Write-Host "ERROR: ollama.exe not found in IPEX directory" -ForegroundColor Red
        Pop-Location
        exit 1
    }
}
catch {
    Write-Host "ERROR: Failed to start Ollama: $_" -ForegroundColor Red
    Pop-Location
    exit 1
}
finally {
    Pop-Location
}
