from datetime import datetime

from pydantic import BaseModel, ConfigDict


class EvaluationRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    experiment_id: int
    evaluator: str
    evaluator_version: str | None
    protocol: str | None
    created_at: datetime
    status: str