
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class ExperimentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tracker_id: int
    dataset_id: int
    sequence_id: int | None
    name: str
    config: dict[str, Any]
    code_version: str | None
    started_at: datetime | None
    status: str
    source: str
    source_document_id: str | None
    source_experiment_id: str | None
    created_at: datetime
