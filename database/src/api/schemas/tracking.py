
from pydantic import BaseModel, ConfigDict


class TrackingResultResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    experiment_id: int
    sequence_id: int
    frame: int
    track_id: int
    bbox_left: float
    bbox_top: float
    bbox_width: float
    bbox_height: float
    confidence: float | None
    class_id: int | None
