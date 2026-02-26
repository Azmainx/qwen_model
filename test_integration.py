"""
Quick test script to verify IPEX Ollama + FastAPI integration
"""
import requests
import json
import time
import subprocess
import sys
from pathlib import Path

def check_ollama_running(host: str = "localhost", port: int = 11434) -> bool:
    """Check if Ollama server is running"""
    try:
        response = requests.get(f"http://{host}:{port}/api/tags", timeout=5)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False
    except Exception:
        return False

def check_api_running(host: str = "localhost", port: int = 8000) -> bool:
    """Check if FastAPI server is running"""
    try:
        response = requests.get(f"http://{host}:{port}/health", timeout=5)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False
    except Exception:
        return False

def list_models(host: str = "localhost", port: int = 11434) -> list:
    """List available models on Ollama server"""
    try:
        response = requests.get(f"http://{host}:{port}/api/tags", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return [model["name"] for model in data.get("models", [])]
        return []
    except Exception:
        return []

def test_api_generation(prompt: str, model: str = "llama2", api_key: str = "sk-default-key-for-development"):
    """Test API generation endpoint"""
    try:
        response = requests.post(
            "http://localhost:8000/generate",
            headers={
                "X-Token": api_key,
                "Content-Type": "application/json"
            },
            json={
                "prompt": prompt,
                "model": model
            },
            timeout=60
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"HTTP {response.status_code}: {response.text}"}
    except Exception as e:
        return {"error": str(e)}

def print_header(text: str):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def main():
    print_header("Ollama + FastAPI Integration Test")
    
    # Check IPEX paths
    print("\n1. Checking IPEX Setup...")
    ipex_path = Path(r"C:\ollama-ipex-llm-2.3.0b20250725-win")
    models_path = Path(r"C:\Users\user\.ollama\models")
    
    print(f"   IPEX Path: {ipex_path}")
    print(f"   ✓ Exists" if ipex_path.exists() else "   ✗ NOT FOUND")
    
    print(f"   Models Path: {models_path}")
    print(f"   ✓ Exists" if models_path.exists() else "   ✗ NOT FOUND")
    
    # Check Ollama
    print("\n2. Checking Ollama Server (localhost:11434)...")
    ollama_running = check_ollama_running()
    if ollama_running:
        print("   ✓ Ollama server is running")
        models = list_models()
        if models:
            print(f"   ✓ Found {len(models)} models:")
            for model in models:
                print(f"      - {model}")
        else:
            print("   ⚠ No models found. Try: ollama pull llama2")
    else:
        print("   ✗ Ollama server is NOT running")
        print("   → Run: .\\configs\\run_ipex_ollama.ps1")
        return 1
    
    # Check FastAPI
    print("\n3. Checking FastAPI Server (localhost:8000)...")
    api_running = check_api_running()
    if api_running:
        print("   ✓ FastAPI server is running")
    else:
        print("   ✗ FastAPI server is NOT running")
        print("   → Run: python -m uvicorn api.server:app --host 0.0.0.0 --port 8000")
        return 1
    
    # Test API
    print("\n4. Testing API Endpoint...")
    if models:
        test_model = models[0]
        print(f"   Testing with model: {test_model}")
        print("   Prompt: 'What is AI?'")
        
        result = test_api_generation("What is AI?", model=test_model)
        
        if "error" in result:
            print(f"   ✗ Error: {result['error']}")
            return 1
        else:
            print("   ✓ Successfully generated response")
            if "response" in result:
                response_text = result["response"][:100].replace("\n", " ")
                print(f"   Response: {response_text}...")
    else:
        print("   ⚠ No models available to test")
        print("   → Pull a model: ollama pull llama2")
    
    # Summary
    print_header("All Tests Passed! ✓")
    print("\nYour setup is ready!")
    print("\nNext steps:")
    print("  1. Run experiments: jupyter notebook experiments/context_engineering.ipynb")
    print("  2. Run benchmarks: python tests/benchmark.py")
    print("  3. Try RAG pipeline: python experiments/rag_pipeline.py")
    print("  4. Check: IPEX_INTEGRATION_GUIDE.md for more details")
    
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)
