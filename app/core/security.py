from fastapi import Security, HTTPException
from fastapi.security.api_key import APIKeyHeader
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.core.config import settings

# Rate Limiter setup
limiter = Limiter(key_func=get_remote_address)

# API Key Header check
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def get_api_key(api_key: str = Security(api_key_header)):
    if api_key == settings.APP_API_KEY:
        return api_key
    raise HTTPException(
        status_code=403, 
        detail="Invalid or missing API Key. Use X-API-Key header."
    )