from typing import Any

from pydantic import BaseModel, ConfigDict


class BenchmarkTrackerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    source_key: str
    name: str
    family: str | None
    description: str | None
    repository_url: str | None
    source_metadata: dict[str, Any] | None