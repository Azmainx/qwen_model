# Path Configuration Reference

This guide shows where to update paths if your IPEX or Models directories are different.

## Your Current Setup

- **IPEX**: `C:\ollama-ipex-llm-2.3.0b20250725-win`
- **Models**: `C:\Users\user\.ollama\models`
- **Project**: `e:\backup\dev.all\cyber\model_optimize\ollama-project`

## Files That Reference Paths

### 1. PowerShell Launcher: `configs/run_ipex_ollama.ps1`

```powershell
# Line 5-6: Update these if paths are different
$IPEX_PATH = "C:\ollama-ipex-llm-2.3.0b20250725-win"
$MODELS_PATH = "C:\Users\user\.ollama\models"
```

**To update:**
1. Open file in VS Code
2. Press Ctrl+H (Find and Replace)
3. Find: `C:\ollama-ipex-llm-2.3.0b20250725-win`
4. Replace with your IPEX path
5. Do same for models path

### 2. Batch Launcher: `configs/run_ipex_ollama.bat`

```batch
REM Line 6-7: Update these if paths are different
set IPEX_PATH=C:\ollama-ipex-llm-2.3.0b20250725-win
set MODELS_PATH=C:\Users\user\.ollama\models
```

**To update:**
Same as above but in the batch file.

### 3. Config JSON: `configs/ollama_config.json`

```json
{
  "ollama": {
    "ipex_path": "C:\\ollama-ipex-llm-2.3.0b20250725-win",
    "models_path": "C:\\Users\\user\\.ollama\\models"
  }
}
```

**Note:** Backslashes must be escaped with `\\` in JSON!

**To update:**
1. Open file in VS Code
2. Find the paths
3. Replace with your paths
4. Make sure to use `\\` not `\`

### 4. Setup Script: `setup.ps1`

```powershell
# Line 24: Update if IPEX path is different
$ipexPath = "C:\ollama-ipex-llm-2.3.0b20250725-win"

# Line 27: Update if models path is different
$modelsPath = "C:\Users\user\.ollama\models"
```

### 5. Setup Batch: `setup.bat`

```batch
REM Line 27: Update if IPEX path is different
if exist "C:\ollama-ipex-llm-2.3.0b20250725-win" (

REM Line 35: Update if models path is different
if exist "C:\Users\user\.ollama\models" (
```

### 6. Integration Test: `test_integration.py`

```python
# Line 65: Update if IPEX path is different
ipex_path = Path(r"C:\ollama-ipex-llm-2.3.0b20250725-win")

# Line 67: Update if models path is different
models_path = Path(r"C:\Users\user\.ollama\models")
```

## Quick Replace Commands

If your paths are different, use these PowerShell commands to update all files:

```powershell
# Example: If IPEX is at C:\ollama-gpu-2.3 instead
$oldPath = "C:\ollama-ipex-llm-2.3.0b20250725-win"
$newPath = "C:\ollama-gpu-2.3"

# Replace in all files
Get-ChildItem -Recurse -Include "*.ps1", "*.bat", "*.json", "*.py" |
  ForEach-Object {
    (Get-Content $_) -replace [regex]::Escape($oldPath), $newPath |
    Set-Content $_
  }
```

## Finding Your Paths

### Find IPEX Installation
```powershell
# Search for ollama.exe
Get-ChildItem -Path "C:\" -Name "ollama.exe" -Recurse -ErrorAction SilentlyContinue
```

### Find Models Directory
```powershell
# Check standard location
Get-ChildItem "C:\Users\$env:USERNAME\.ollama\models"

# Or if custom location
Get-ChildItem -Path "C:\" -Name "*.gguf" -Recurse -ErrorAction SilentlyContinue
```

## Verify Paths Work

Run this to verify your paths:

```powershell
$ipexPath = "C:\ollama-ipex-llm-2.3.0b20250725-win"
$modelsPath = "C:\Users\user\.ollama\models"

Write-Host "IPEX Path: $ipexPath"
Write-Host "  Exists: $(Test-Path $ipexPath)"
Write-Host ""
Write-Host "Models Path: $modelsPath"
Write-Host "  Exists: $(Test-Path $modelsPath)"
Write-Host "  Models:"
Get-ChildItem $modelsPath -Recurse -Filter "*.gguf" | Select-Object Name
```

## Environment Variables

You can also use environment variables instead of hardcoding paths:

```powershell
# Set environment variable
$env:OLLAMA_PATH = "C:\ollama-ipex-llm-2.3.0b20250725-win"
$env:OLLAMA_MODELS = "C:\Users\user\.ollama\models"

# Then in scripts, reference them
$IPEX_PATH = $env:OLLAMA_PATH
$MODELS_PATH = $env:OLLAMA_MODELS
```

## Default Ollama Paths by OS

### Windows
- Default models: `%USERPROFILE%\.ollama\models`
- Custom via env: `OLLAMA_MODELS` variable

### Linux/macOS
- Default models: `~/.ollama/models`
- Custom via env: `OLLAMA_MODELS` variable

## Need Help?

1. **Verify IPEX exists**: Check file explorer at the IPEX path
2. **Verify models exist**: Check file explorer at models path
3. **Test paths in PowerShell**: Use `Test-Path` command above
4. **Check environment variables**: `$env:OLLAMA_MODELS`
5. **Run installer again**: `.\setup.ps1` will verify paths

See `IPEX_INTEGRATION_GUIDE.md` for more details.
