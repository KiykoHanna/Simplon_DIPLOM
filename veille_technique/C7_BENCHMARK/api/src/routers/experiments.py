
from fastapi import APIRouter, HTTPException, status

from src.schemas.experiment import ExperimentRequest
from src.schemas.experiment_result import ExperimentResponse
from src.services.experiment_service import (
    create_experiment,
    get_experiment,
)

router = APIRouter(prefix="/experiments", tags=["Experiments"])


@router.post(
    "/",
    response_model=ExperimentResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def launch_experiment(request: ExperimentRequest):
    return create_experiment(request)


@router.get(
    "/{experiment_id}",
    response_model=ExperimentResponse,
)
async def retrieve_experiment(experiment_id: str):
    experiment = get_experiment(experiment_id)

    if experiment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experiment not found",
        )

    return experiment
