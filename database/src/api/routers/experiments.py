
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.experiment import ExperimentResponse
from database.crud.experiment import experiment, tracker
from database.crud.dataset import dataset, sequence

router = APIRouter(tags=["Experiments"], dependencies=[Depends(get_current_user)],)


@router.get(
    "/experiments",
    response_model=list[ExperimentResponse],
)
def get_experiments(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return experiment.get_all(db, offset=offset, limit=limit)


@router.get(
    "/experiments/by-tracker/{tracker_id}",
    response_model=list[ExperimentResponse],
)
def get_experiments_by_tracker(
    tracker_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if tracker.get(db, tracker_id) is None:
        raise HTTPException(status_code=404, detail="Tracker not found")
    return experiment.get_by_tracker(
        db, tracker_id, offset=offset, limit=limit
    )


@router.get(
    "/experiments/by-dataset/{dataset_id}",
    response_model=list[ExperimentResponse],
)
def get_experiments_by_dataset(
    dataset_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if dataset.get(db, dataset_id) is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return experiment.get_by_dataset(
        db, dataset_id, offset=offset, limit=limit
    )


@router.get(
    "/experiments/by-sequence/{sequence_id}",
    response_model=list[ExperimentResponse],
)
def get_experiments_by_sequence(
    sequence_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if sequence.get(db, sequence_id) is None:
        raise HTTPException(status_code=404, detail="Sequence not found")
    return experiment.get_by_sequence(
        db, sequence_id, offset=offset, limit=limit
    )


@router.get(
    "/experiments/{experiment_id}",
    response_model=ExperimentResponse,
)
def get_experiment(
    experiment_id: int,
    db: Session = Depends(get_db),
):
    result = experiment.get(db, experiment_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail="Experiment not found"
        )
    return result
