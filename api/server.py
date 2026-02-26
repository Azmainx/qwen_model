"""
FastAPI wrapper for Ollama model serving
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import requests
import logging
# relative import so package mode works when running uvicorn from project root
from .auth import validate_api_key

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Ollama API Wrapper", version="1.0.0")

# serve frontend assets under /static
app.mount("/static", StaticFiles(directory="static", html=True), name="static")

# Configuration
OLLAMA_BASE_URL = "http://localhost:11434"
API_TIMEOUT = 300  # 5 minutes

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

from pydantic import BaseModel


class GenerateRequest(BaseModel):
    prompt: str
    model: str = "llama2"


@app.post("/generate")
async def generate(
    request: GenerateRequest,
    api_key: str = Depends(validate_api_key)
):
    """
    Generate text using Ollama model
    
    Args:
        request: object containing prompt and model
        api_key: API key for authentication
    
    Returns:
        Generated text response
    """
    prompt = request.prompt
    model = request.model
    try:
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False
        }
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json=payload,
            timeout=API_TIMEOUT
        )
        response.raise_for_status()
        
        return response.json()
    
    except requests.exceptions.ConnectionError:
        logger.error("Failed to connect to Ollama server")
        raise HTTPException(status_code=503, detail="Ollama server unavailable")
    except requests.exceptions.Timeout:
        logger.error("Request timeout")
        raise HTTPException(status_code=504, detail="Request timeout")
    except Exception as e:
        logger.error(f"Error during generation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

class EmbedRequest(BaseModel):
    text: str
    model: str = "nomic-embed-text"


@app.post("/embed")
async def embed(
    request: EmbedRequest,
    api_key: str = Depends(validate_api_key)
):
    """
    Generate embeddings using Ollama model
    
    Args:
        request: object containing text and model
        api_key: API key for authentication
    
    Returns:
        Embedding vector
    """
    text = request.text
    model = request.model
    try:
        payload = {
            "model": model,
            "prompt": text
        }
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/embeddings",
            json=payload,
            timeout=API_TIMEOUT
        )
        response.raise_for_status()
        
        return response.json()
    
    except Exception as e:
        logger.error(f"Error during embedding: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

from fastapi.responses import RedirectResponse


@app.get("/", include_in_schema=False)
async def root():
    """Serve the chat UI from static files"""
    return RedirectResponse(url="/static/index.html")

@app.get("/chat", include_in_schema=False)
async def chat_page():
    """Convenience redirect"""
    return RedirectResponse(url="/")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
