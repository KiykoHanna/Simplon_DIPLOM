from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class BenchmarkResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    benchmark_tracker_id: int
    benchmark_name: str
    dataset_name: str
    metric_name: str
    metric_value: float | None
    rank: int | None
    source_url: str | None
    scraped_at: datetime
    raw_data: dict[str, Any] | None