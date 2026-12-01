
from pydantic import BaseModel, ConfigDict


class TrackerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    family: str | None
    version: str | None
    description: str | None
    repository_url: str | None
    supports_reid: bool
