# IPEX Integration Guide for Ollama Project

## Your Setup Overview

You have:
- **IPEX Ollama**: `C:\ollama-ipex-llm-2.3.0b20250725-win` (GPU-accelerated)
- **Models**: `C:\Users\user\.ollama\models` (your model storage)

This guide shows how to use them with the ollama-project.

## Quick Start - 3 Steps

### Step 1: Start IPEX Ollama Server

**Option A: Using PowerShell (Recommended)**
```powershell
# Navigate to project
cd e:\backup\dev.all\cyber\model_optimize\ollama-project

# Run the IPEX launcher
.\configs\run_ipex_ollama.ps1
```

**Option B: Using Batch File**
```cmd
# Navigate to project
cd e:\backup\dev.all\cyber\model_optimize\ollama-project

# Run the batch launcher
.\configs\run_ipex_ollama.bat
```

Expected output:
```
=========================================
IPEX-Accelerated Ollama Server Launcher
=========================================

Configuration:
  IPEX Path:    C:\ollama-ipex-llm-2.3.0b20250725-win
  Models Path:  C:\Users\user\.ollama\models
  Host:         0.0.0.0:11434
  Keep Alive:   10m

Setting environment variables...
  OLLAMA_HOST = 0.0.0.0:11434
  OLLAMA_MODELS = C:\Users\user\.ollama\models
  OLLAMA_KEEP_ALIVE = 10m

Starting IPEX-accelerated Ollama server...
Listening on: http://0.0.0.0:11434
```

**Keep this terminal open** - it will show when models load and any errors.

### Step 2: Start FastAPI Server (New Terminal)

```powershell
# Activate your environment (if needed)
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies if not done
pip install -r requirements.txt

# Start the API server
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

### Step 3: Test the Setup

**Option A: Using cURL**
```powershell
# Test health endpoint
curl -X GET http://localhost:8000/health

# Generate text (with API key header)
curl -X POST http://localhost:8000/generate `
  -H "X-Token: sk-default-key-for-development" `
  -H "Content-Type: application/json" `
  -d '{
    "prompt": "What is machine learning?",
    "model": "llama2"
  }'
```

**Option B: Using Python**
```python
import requests

# Test API
response = requests.post(
    "http://localhost:8000/generate",
    headers={"X-Token": "sk-default-key-for-development"},
    json={
        "prompt": "Hello, world!",
        "model": "llama2"
    }
)
print(response.json())
```

## Configuration Files

### 1. IPEX Paths (`configs/ollama_config.json`)
```json
{
  "ollama": {
    "base_url": "http://localhost:11434",
    "ipex_enabled": true,
    "ipex_path": "C:\\ollama-ipex-llm-2.3.0b20250725-win",
    "models_path": "C:\\Users\\user\\.ollama\\models"
  }
}
```

### 2. GPU Setup (`configs/gpu_env.sh` - Linux/WSL)
```bash
# For Intel Arc GPU (XPU)
export IPEX_XPU_DEVICE=0

# For NVIDIA GPU (CUDA)
# export CUDA_VISIBLE_DEVICES=0

# For AMD GPU (ROCm)
# export HIP_VISIBLE_DEVICES=0
```

### 3. Launch Scripts
- `configs/run_ipex_ollama.ps1` - PowerShell launcher (recommended)
- `configs/run_ipex_ollama.bat` - Batch launcher (alternative)

These scripts automatically:
- Set OLLAMA_HOST to `0.0.0.0:11434`
- Point OLLAMA_MODELS to your models directory
- Navigate to IPEX installation
- Start the server with GPU acceleration

## Using Available Models

### List Your Models
```powershell
# Check what models you have
Get-ChildItem "C:\Users\user\.ollama\models\models"
```

### Use Specific Models in API

**Pull a model first** (only needs to be done once):
```powershell
# From the IPEX installation directory
cd "C:\ollama-ipex-llm-2.3.0b20250725-win"
.\ollama.exe pull llama2
# or
.\ollama.exe pull mistral
```

**Use in API requests**:
```powershell
# Generate with specific model
curl -X POST http://localhost:8000/generate `
  -H "X-Token: sk-default-key-for-development" `
  -H "Content-Type: application/json" `
  -d '{
    "prompt": "Explain quantum computing",
    "model": "mistral"
  }'
```

## Advanced: Docker Setup

If you want to use Docker for the API (but Ollama locally):

```powershell
# Make sure Ollama is running (Step 1 above)

# Build and run API container
docker-compose up api --build
```

The API container will connect to your local IPEX Ollama via `host.docker.internal:11434`

## Troubleshooting

### Issue: "Connection refused" at 11434
- ✅ Make sure Step 1 (Ollama server) is running
- ✅ Check that `run_ipex_ollama.ps1` didn't error
- ✅ Verify IPEX path is correct: `C:\ollama-ipex-llm-2.3.0b20250725-win`

### Issue: API server won't start
- ✅ Make sure port 8000 is not in use: `netstat -ano | findstr :8000`
- ✅ Kill any process using it: `taskkill /PID <PID> /F`
- ✅ Check Python environment is activated

### Issue: Models not loading
- ✅ Verify models directory: `C:\Users\user\.ollama\models` exists
- ✅ Check OLLAMA_MODELS env var is set correctly
- ✅ Try pulling a model: `ollama pull llama2`

### Issue: GPU not being used
- ✅ For Intel Arc: Set `IPEX_XPU_DEVICE=0` in environment
- ✅ For NVIDIA: Set `CUDA_VISIBLE_DEVICES=0`
- ✅ Check IPEX supports your GPU: https://github.com/intel/intel-extension-for-transformers

## Performance Tips

1. **IPEX acceleration is enabled by default** - your GPU will auto-accelerate llama-based models
2. **Adjust thread count** in `gpu_env.sh`:
   ```bash
   export OMP_NUM_THREADS=8  # Increase for more CPU cores
   ```
3. **Keep-alive setting**: Models stay in memory for 10 minutes by default
   ```bash
   export OLLAMA_KEEP_ALIVE=30m  # Longer keep-alive = faster responses
   ```
4. **Context window**: Configured in `ollama_config.json` - larger = more memory needed

## Complete Workflow Example

```powershell
# Terminal 1: Start Ollama Server
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
.\configs\run_ipex_ollama.ps1
# Wait for: "Listening on: http://0.0.0.0:11434"

# Terminal 2: Start FastAPI Server
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.server:app --host 0.0.0.0 --port 8000
# Wait for: "Application startup complete"

# Terminal 3: Run experiments
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
jupyter notebook experiments/context_engineering.ipynb

# Terminal 4: Run benchmarks
cd e:\backup\dev.all\cyber\model_optimize\ollama-project
python tests/benchmark.py  # Profiles GPU and performance

# Terminal 5: Test API
curl -X POST http://localhost:8000/generate `
  -H "X-Token: sk-default-key-for-development" `
  -H "Content-Type: application/json" `
  -d '{ "prompt": "Hello", "model": "llama2" }'
```

## Next Steps

1. ✅ Edit `configs/run_ipex_ollama.ps1` if IPEX path is different
2. ✅ Update API key in environment: `$env:API_KEYS = "your-secret-key"`
3. ✅ Configure models in `ollama_config.json`
4. ✅ Run benchmarks to baseline GPU performance
5. ✅ Explore RAG pipeline in `experiments/rag_pipeline.py`
