import httpx

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
)
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.schemas.annotation import Annotation
from src.services.database_client import get_annotations


router = APIRouter(
    prefix="/annotations",
    tags=["Annotations"],
)

security = HTTPBearer()


@router.get(
    "/by-sequence/{sequence_id}",
    response_model=list[Annotation],
)
async def get_sequence_annotations(
    sequence_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    try:
        return await get_annotations(
            sequence_id=sequence_id,
            token=credentials.credentials,
            offset=offset,
            limit=limit,
        )
    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=error.response.status_code,
            detail="Database API request failed",
        ) from error
    except httpx.RequestError as error:
        raise HTTPException(
            status_code=502,
            detail="Database API is unavailable",
        ) from error