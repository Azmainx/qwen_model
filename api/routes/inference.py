"""
Inference endpoints for Ollama models
"""
from fastapi import APIRouter, HTTPException, Depends, Body
from pydantic import BaseModel
from typing import Optional
import logging
from ..auth import validate_api_key

router = APIRouter(prefix="/api/v1/inference", tags=["inference"])
logger = logging.getLogger(__name__)

class GenerateRequest(BaseModel):
    """Request model for text generation"""
    prompt: str
    model: str = "llama2"
    temperature: float = 0.7
    top_p: float = 0.9
    max_tokens: int = 512

class GenerateResponse(BaseModel):
    """Response model for text generation"""
    text: str
    model: str
    tokens_used: int

@router.post("/generate", response_model=GenerateResponse)
async def generate_text(
    request: GenerateRequest = Body(...),
    api_key: str = Depends(validate_api_key)
):
    """
    Generate text using specified model
    
    Args:
        request: Generation request with prompt and parameters
        api_key: Valid API key
    
    Returns:
        Generated text response
    """
    # Implementation will be integrated with Ollama server
    return {
        "text": f"Generated response for: {request.prompt}",
        "model": request.model,
        "tokens_used": 0
    }

@router.get("/models")
async def list_models(api_key: str = Depends(validate_api_key)):
    """List available models"""
    return {"models": ["llama2", "mistral", "neural-chat"]}
