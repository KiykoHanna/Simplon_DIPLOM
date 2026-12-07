
from datetime import datetime, timezone
from uuid import uuid4

from src.schemas.experiment import ExperimentRequest
from src.schemas.experiment_result import ExperimentResponse


experiments: dict[str, ExperimentResponse] = {}


def create_experiment(
    request: ExperimentRequest,
) -> ExperimentResponse:
    experiment = ExperimentResponse(
        experiment_id=str(uuid4()),
        sequence_id=request.sequence_id,
        model_name=request.model_name,
        status="pending",
        created_at=datetime.now(timezone.utc),
        message="Experiment registered. Execution not started.",
    )

    experiments[experiment.experiment_id] = experiment

    return experiment


def get_experiment(
    experiment_id: str,
) -> ExperimentResponse | None:
    return experiments.get(experiment_id)
