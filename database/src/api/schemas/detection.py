from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DetectionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    detection_set_id: int
    frame: int
    bbox_left: float
    bbox_top: float
    bbox_width: float
    bbox_height: float
    confidence: float | None
    class_id: int | None


class DetectionSetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sequence_id: int
    source: str
    detector_name: str | None
    created_at: datetime