# Quick Start Guide - IPEX Ollama + Project

## TL;DR - 3 Commands

```powershell
# Terminal 1: Start Ollama
.\configs\run_ipex_ollama.ps1

# Terminal 2: Start API
.\setup.ps1  # First time only
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000

# Terminal 3: Test it
python test_integration.py
```

## Installation (First Time Only)

### Option A: Automated Setup (Recommended)
```powershell
.\setup.ps1  # Handles everything
```

### Option B: Manual Setup
```powershell
# Create virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

## Usage

### 1. Start Ollama Server (Terminal 1)
```powershell
.\configs\run_ipex_ollama.ps1
```
Watch for: `Listening on: http://0.0.0.0:11434`

### 2. Start FastAPI (Terminal 2)
```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
```
Watch for: `Application startup complete`

### 3. Test It Works (Terminal 3)
```powershell
python test_integration.py
```

## API Usage

### Using cURL
```powershell
$headers = @{"X-Token" = "sk-default-key-for-development"}
$body = @{"prompt" = "Hello"; "model" = "llama2"} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/generate" `
  -Headers $headers `
  -Body $body `
  -Method Post
```

### Using Python
```python
import requests

response = requests.post(
    "http://localhost:8000/generate",
    headers={"X-Token": "sk-default-key-for-development"},
    json={"prompt": "Your question", "model": "llama2"}
)
print(response.json())
```

### Using Browser
Open: http://localhost:8000/docs

## Where Your Files Are

- **Project**: `e:\backup\dev.all\cyber\model_optimize\ollama-project`
- **IPEX**: `C:\ollama-ipex-llm-2.3.0b20250725-win`
- **Models**: `C:\Users\user\.ollama\models`

## Key Features Ready to Use

✅ **FastAPI Server** - RESTful API with authentication
✅ **GPU Acceleration** - IPEX optimized Ollama
✅ **RAG Pipeline** - LangChain + FAISS for retrieval
✅ **Benchmarking** - GPU profiling tools
✅ **Jupyter Notebook** - For experimentation
✅ **Docker Support** - Optional containerization

## Configuration

All settings in: `configs/ollama_config.json`

Key settings:
```json
{
  "ollama": {
    "base_url": "http://localhost:11434",
    "ipex_path": "C:\\ollama-ipex-llm-2.3.0b20250725-win",
    "models_path": "C:\\Users\\user\\.ollama\\models"
  }
}
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Connection refused" | Make sure Ollama is running (Terminal 1) |
| "Port 8000 already in use" | Kill process: `taskkill /PID <ID> /F` |
| "Models not found" | Pull model: `ollama pull llama2` |
| "GPU not used" | Check IPEX supports your GPU |

## Next Steps

1. **Experiment**: Open `experiments/context_engineering.ipynb`
2. **Benchmark**: Run `python tests/benchmark.py`
3. **Deploy**: Use `docker-compose up api`
4. **Full Docs**: Read `IPEX_INTEGRATION_GUIDE.md`

## Support Files

- `IPEX_INTEGRATION_GUIDE.md` - Complete integration guide
- `README.md` - Project documentation
- `configs/run_ipex_ollama.ps1` - Ollama launcher
- `test_integration.py` - Integration tester
