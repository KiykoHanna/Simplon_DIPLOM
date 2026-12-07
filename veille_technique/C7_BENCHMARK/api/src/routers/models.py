
from fastapi import APIRouter

from src.schemas.model import ModelInfo
from src.services.model_registry import get_models

router = APIRouter(prefix="/models", tags=["Models"])


@router.get("/", response_model=list[ModelInfo])
async def list_models():
    return get_models()
