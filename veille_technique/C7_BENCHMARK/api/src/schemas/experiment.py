
from typing import Literal

from pydantic import BaseModel, Field


class ExperimentRequest(BaseModel):
    sequence_id: int = Field(gt=0)
    model_name: Literal["AgentFormer", "SingularTrajectory"]
    observation_length: int = Field(default=8, gt=0)
    prediction_horizon: int = Field(default=12, gt=0)
    frame_interval: int = Field(default=1, gt=0)
