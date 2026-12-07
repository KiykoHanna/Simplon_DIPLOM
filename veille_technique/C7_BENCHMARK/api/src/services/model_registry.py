
from src.schemas.model import ModelInfo


MODELS = [
    ModelInfo(
        name="AgentFormer",
        description="Transformer-based trajectory prediction model",
        status="in_progress",
    ),
    ModelInfo(
        name="SingularTrajectory",
        description="Diffusion-based trajectory prediction model",
        status="in_progress",
    ),
]


def get_models() -> list[ModelInfo]:
    return MODELS
