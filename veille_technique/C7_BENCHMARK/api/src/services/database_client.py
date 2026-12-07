import httpx

from src.config import settings
from src.schemas.annotation import Annotation


async def get_annotations(
    sequence_id: int,
    token: str,
    offset: int = 0,
    limit: int = 100,
) -> list[Annotation]:
    url = (
        f"{settings.database_api_url}"
        f"/annotations/by-sequence/{sequence_id}"
    )

    headers = {
        "Authorization": f"Bearer {token}",
    }

    params = {
        "offset": offset,
        "limit": limit,
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(
            url,
            headers=headers,
            params=params,
            timeout=30.0,
        )
        response.raise_for_status()
        return [Annotation.model_validate(item) for item in response.json()]