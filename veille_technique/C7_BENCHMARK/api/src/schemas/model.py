
from pydantic import BaseModel


class ModelInfo(BaseModel):
    name: str
    description: str
    status: str
