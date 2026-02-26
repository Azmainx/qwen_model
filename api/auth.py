"""
API key validation and authentication
"""
import os
from fastapi import HTTPException, Header
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# Load API keys from environment or config
VALID_API_KEYS = set(
    os.getenv("API_KEYS", "sk-default-key-for-development").split(",")
)

def validate_api_key(x_token: Optional[str] = Header(None)) -> str:
    """
    Validate API key from request header
    
    Args:
        x_token: API key passed in X-Token header
    
    Returns:
        Valid API key
    
    Raises:
        HTTPException: If API key is invalid or missing
    """
    if not x_token:
        logger.warning("Request made without API key")
        raise HTTPException(
            status_code=401,
            detail="API key required"
        )
    
    if x_token not in VALID_API_KEYS:
        logger.warning(f"Invalid API key attempted: {x_token[:10]}...")
        raise HTTPException(
            status_code=403,
            detail="Invalid API key"
        )
    
    return x_token

def load_api_keys_from_file(filepath: str) -> set:
    """
    Load API keys from file (one per line)
    
    Args:
        filepath: Path to API keys file
    
    Returns:
        Set of valid API keys
    """
    try:
        with open(filepath, 'r') as f:
            keys = {line.strip() for line in f if line.strip()}
        logger.info(f"Loaded {len(keys)} API keys from {filepath}")
        return keys
    except FileNotFoundError:
        logger.error(f"API keys file not found: {filepath}")
        return set()
