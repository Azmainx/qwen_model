# PowerShell script to set up development environment

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Ollama Project Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Get script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Configuration
$Python = "C:\Program Files\Python312\python.exe"
$VenvName = ".venv"
$VenvPath = Join-Path $scriptDir $VenvName

Write-Host "1. Checking Python Installation..." -ForegroundColor Yellow
if (Test-Path $Python) {
    $version = & $Python --version
    Write-Host "✓ Found: $version" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found at: $Python" -ForegroundColor Red
    Write-Host "Please install Python 3.9+ from: https://www.python.org" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "2. Creating Virtual Environment..." -ForegroundColor Yellow
if (Test-Path $VenvPath) {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
} else {
    & $Python -m venv $VenvName
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

Write-Host ""
Write-Host "3. Activating Virtual Environment..." -ForegroundColor Yellow
$activateScript = Join-Path $VenvPath "Scripts\Activate.ps1"
if (Test-Path $activateScript) {
    & $activateScript
    Write-Host "✓ Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "✗ Activation script not found" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "4. Installing Python Dependencies..." -ForegroundColor Yellow
$reqFile = Join-Path $scriptDir "requirements.txt"
if (Test-Path $reqFile) {
    pip install -r $reqFile --quiet
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "✗ requirements.txt not found" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "5. Verifying IPEX Installation..." -ForegroundColor Yellow
$ipexPath = "C:\ollama-ipex-llm-2.3.0b20250725-win"
if (Test-Path $ipexPath) {
    Write-Host "✓ IPEX installation found" -ForegroundColor Green
    Write-Host "  Path: $ipexPath" -ForegroundColor Gray
} else {
    Write-Host "⚠ IPEX not found at: $ipexPath" -ForegroundColor Yellow
    Write-Host "  Make sure IPEX is installed or update the path in:" -ForegroundColor Gray
    Write-Host "    - configs/run_ipex_ollama.ps1" -ForegroundColor Gray
    Write-Host "    - configs/ollama_config.json" -ForegroundColor Gray
}

Write-Host ""
Write-Host "6. Verifying Models Directory..." -ForegroundColor Yellow
$modelsPath = "C:\Users\user\.ollama\models"
if (Test-Path $modelsPath) {
    $modelCount = (Get-ChildItem $modelsPath -Recurse -Filter "*.bin" -ErrorAction SilentlyContinue | Measure-Object).Count
    Write-Host "✓ Models directory found" -ForegroundColor Green
    Write-Host "  Path: $modelsPath" -ForegroundColor Gray
    if ($modelCount -gt 0) {
        Write-Host "  Models: $modelCount files found" -ForegroundColor Gray
    } else {
        Write-Host "  ⚠ No model files found (empty directory)" -ForegroundColor Yellow
    }
} else {
    Write-Host "⚠ Models directory not found: $modelsPath" -ForegroundColor Yellow
    Write-Host "  Models will be downloaded when needed: ollama pull <model>" -ForegroundColor Gray
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete! 🎉" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Start Ollama Server (in NEW terminal):" -ForegroundColor White
Write-Host "   .\configs\run_ipex_ollama.ps1" -ForegroundColor Green
Write-Host ""
Write-Host "2. Start FastAPI Server (in ANOTHER NEW terminal):" -ForegroundColor White
Write-Host "   .\.venv\Scripts\Activate.ps1" -ForegroundColor Green
Write-Host "   python -m uvicorn api.server:app --host 0.0.0.0 --port 8000" -ForegroundColor Green
Write-Host ""
Write-Host "3. Test Integration:" -ForegroundColor White
Write-Host "   python test_integration.py" -ForegroundColor Green
Write-Host ""
Write-Host "4. Run Experiments:" -ForegroundColor White
Write-Host "   jupyter notebook experiments/context_engineering.ipynb" -ForegroundColor Green
Write-Host ""
Write-Host "5. Run Benchmarks:" -ForegroundColor White
Write-Host "   python tests/benchmark.py" -ForegroundColor Green
Write-Host ""
Write-Host "Documentation:" -ForegroundColor Cyan
Write-Host "   - README.md - Project overview" -ForegroundColor Gray
Write-Host "   - IPEX_INTEGRATION_GUIDE.md - IPEX setup details" -ForegroundColor Gray
Write-Host ""
