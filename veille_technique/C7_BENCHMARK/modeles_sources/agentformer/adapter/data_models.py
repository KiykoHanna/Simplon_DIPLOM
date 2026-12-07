
from dataclasses import dataclass


@dataclass
class SequenceMetadata:
    sequence_id: int
    dataset_name: str
    sequence_name: str
    width: int
    height: int
    fps: float
    frame_count: int


@dataclass
class AgentFormerInput:
    annotations: list[dict]
    class_mapping: dict[int, str]
    metadata: SequenceMetadata
    observation_length: int
    prediction_horizon: int
    frame_interval: int = 1
