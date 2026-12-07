
from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class ExperimentResponse(BaseModel):
    experiment_id: str
    sequence_id: int
    model_name: str
    status: Literal["pending", "running", "completed", "failed"]
    created_at: datetime
    message: str
