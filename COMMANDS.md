# Command Reference

Quick reference for common operations with your Ollama project.

## Startup Commands

### Start Ollama Server (Terminal 1)
```powershell
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
.\configs\run_ipex_ollama.ps1
```

### Start FastAPI (Terminal 2)
```powershell
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
```

### Run Integration Test (Terminal 3)
```powershell
python test_integration.py
```

## API Requests

### Test Health Endpoint
```powershell
curl http://localhost:8000/health
```

### Generate Text with Default Key
```powershell
$headers = @{"X-Token" = "sk-default-key-for-development"}
$body = @{"prompt" = "Hello World"; "model" = "llama2"} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/generate" `
  -Headers $headers `
  -Body $body `
  -Method Post `
  -ContentType "application/json"
```

### Generate with Custom API Key
```powershell
$headers = @{"X-Token" = "your-secret-key"}
$body = @{"prompt" = "Your prompt"; "model" = "mistral"} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/generate" `
  -Headers $headers `
  -Body $body `
  -Method Post `
  -ContentType "application/json"
```

### Interactive API Documentation
```powershell
# Open browser to:
http://localhost:8000/docs
# Or:
http://localhost:8000/redoc
```

## Model Management

### List Available Models (from Ollama terminal)
```powershell
cd "C:\ollama-ipex-llm-2.3.0b20250725-win"
.\ollama.exe list
```

### Pull New Model
```powershell
cd "C:\ollama-ipex-llm-2.3.0b20250725-win"
.\ollama.exe pull llama2
# or:
.\ollama.exe pull mistral
.\ollama.exe pull neural-chat
```

### Remove Model
```powershell
cd "C:\ollama-ipex-llm-2.3.0b20250725-win"
.\ollama.exe rm llama2
```

### Run Model Directly (for testing)
```powershell
cd "C:\ollama-ipex-llm-2.3.0b20250725-win"
.\ollama.exe run llama2
# Then type your prompts
```

## Testing & Benchmarking

### Run Integration Tests
```powershell
python test_integration.py
```

### Benchmark GPU Performance
```powershell
python tests/benchmark.py
```

### Test Response Quality
```powershell
python tests/response_control.py
```

### Run All Tests with Coverage
```powershell
pytest tests/ -v --cov=api --cov=experiments
```

## Experiments & Notebooks

### Start Jupyter Notebook
```powershell
jupyter notebook experiments/context_engineering.ipynb
```

### Run RAG Pipeline
```powershell
python experiments/rag_pipeline.py
```

### Run Agent Workflows
```powershell
python experiments/agent_env.py
```

## Docker Operations (Optional)

### Build Docker Image
```powershell
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
docker build -f docker/Dockerfile -t ollama-api:latest .
```

### Run Docker Container
```powershell
docker run -p 8000:8000 `
  -e OLLAMA_HOST=http://host.docker.internal:11434 `
  --name ollama-api `
  ollama-api:latest
```

### Docker Compose Up
```powershell
docker-compose up api  # Requires Ollama running on host
```

### Docker Compose Down
```powershell
docker-compose down
```

## Debugging & Troubleshooting

### Check if Ollama is Running
```powershell
netstat -ano | findstr :11434
# Should show connection on port 11434
```

### Check if FastAPI is Running
```powershell
netstat -ano | findstr :8000
# Should show connection on port 8000
```

### Kill Process on Port
```powershell
# Find PID on port 8000
$pid = (Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue).OwningProcess
if ($pid) { taskkill /PID $pid /F }

# Or for 11434
$pid = (Get-NetTCPConnection -LocalPort 11434 -ErrorAction SilentlyContinue).OwningProcess
if ($pid) { taskkill /PID $pid /F }
```

### Test Connection to Ollama
```powershell
curl http://localhost:11434/api/tags -v
```

### Test Connection to FastAPI
```powershell
curl http://localhost:8000/health -v
```

### Activate Python Environment
```powershell
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
.\.venv\Scripts\Activate.ps1
```

### Check Installed Packages
```powershell
pip list
```

### Update a Package
```powershell
pip install --upgrade fastapi
```

## Configuration & Path Changes

### View Current Configuration
```powershell
Get-Content configs\ollama_config.json | ConvertFrom-Json | ConvertTo-Json -Depth 10
```

### Edit Configuration
```powershell
notepad configs\ollama_config.json
# or in VS Code:
code configs\ollama_config.json
```

### Update Paths (if needed)
```powershell
# Backup first
Copy-Item configs\ollama_config.json configs\ollama_config.json.bak

# Edit paths
$config = Get-Content configs\ollama_config.json | ConvertFrom-Json
$config.ollama.ipex_path = "C:\new\path\to\ipex"
$config.ollama.models_path = "C:\new\path\to\models"
$config | ConvertTo-Json -Depth 10 | Set-Content configs\ollama_config.json
```

## Environment Variables

### Set Temporarily (Current Session)
```powershell
$env:OLLAMA_HOST = "0.0.0.0:11434"
$env:OLLAMA_MODELS = "C:\Users\user\.ollama\models"
$env:API_KEY = "your-api-key"
```

### Set Permanently (User)
```powershell
[Environment]::SetEnvironmentVariable("OLLAMA_HOST", "0.0.0.0:11434", "User")
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","User")
```

### Set Permanently (System - Admin Required)
```powershell
[Environment]::SetEnvironmentVariable("OLLAMA_HOST", "0.0.0.0:11434", "Machine")
```

## Logging & Monitoring

### View System Stats While Running
```powershell
# CPU / Memory
Get-Process python | Select-Object Name, CPU, Memory

# GPU (if NVIDIA)
nvidia-smi -l 1  # Updates every 1 second

# Disk I/O
Get-Counter "\PhysicalDisk(_Total)\% Disk Time" -Continuous
```

### View API Logs
```powershell
# Logs go to console when running in terminal
# For persistent logs, modify api/server.py logger config
Get-Content logs\ollama_api.log -Tail 50 -Wait
```

## Python & Environment Utilities

### Check Python Version
```powershell
python --version
# or
python -c "import sys; print(sys.version)"
```

### Verify Package Installation
```powershell
python -c "import fastapi; print(fastapi.__version__)"
```

### Create New Python Script
```powershell
# Create boilerplate
@"
'''
Script description
'''
import requests
import json

# Your code here

if __name__ == '__main__':
    print('Ready to use!')
"@ | Out-File my_script.py
```

## Performance Profiling

### Profile API Endpoint Performance
```powershell
# Simple timing test
$start = Get-Date
curl -X POST http://localhost:8000/generate `
  -H "X-Token: sk-default-key-for-development" `
  -H "Content-Type: application/json" `
  -d '{"prompt": "test", "model": "llama2"}'
$elapsed = (Get-Date) - $start
Write-Host "Duration: $($elapsed.TotalSeconds)s"
```

### Measure Ollama Response Time
```powershell
# Using Python
python -c "
import requests, time
start = time.time()
response = requests.post('http://localhost:11434/api/generate',
  json={'model': 'llama2', 'prompt': 'test', 'stream': False}, timeout=300)
print(f'Response time: {time.time() - start}s')
"
```

## Quick File Operations

### List Project Files
```powershell
Get-ChildItem -Recurse -Include "*.py", "*.ipynb", "*.json" | Sort-Object FullName
```

### Count Lines of Code
```powershell
Get-ChildItem -Recurse -Include "*.py" |
  ForEach-Object { (Get-Content $_).Count } |
  Measure-Object -Sum
```

### Backup Project
```powershell
$timestamp = (Get-Date).ToString("yyyyMMdd_HHmmss")
Copy-Item -Path "e:\backup\dev.all\cyber\model_optimize\ollama-project" `
  -Destination "e:\backup\dev.all\cyber\model_optimize\ollama-project_$timestamp" -Recurse
```

## Useful Aliases

Add these to your PowerShell profile for quick access:

```powershell
# In your profile (notepad $PROFILE)

# Navigate to project
function proj { Set-Location e:\backup\dev.all\cyber\model_optimize\ollama-project }

# Activate environment
function venv { .\.venv\Scripts\Activate.ps1 }

# Start Ollama
function ollama { .\configs\run_ipex_ollama.ps1 }

# Start API
function api { python -m uvicorn api.server:app --host 0.0.0.0 --port 8000 }

# Run tests
function test { python test_integration.py }

# View docs
function docs { Start-Process http://localhost:8000/docs }
```

Then use:
```powershell
proj          # Go to project
venv          # Activate environment  
ollama        # Start Ollama
api           # Start FastAPI
test          # Run integration test
docs          # Open API docs
```

---

See **QUICK_START.md** and **IPEX_INTEGRATION_GUIDE.md** for more information.
