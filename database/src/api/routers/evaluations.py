
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.evaluation import EvaluationRunResponse
from api.schemas.metric import EvaluationMetricResponse
from database.crud.evaluation import (
    evaluation_run,
    evaluation_metric,
)
from database.crud.experiment import experiment

router = APIRouter(tags=["Evaluations"], dependencies=[Depends(get_current_user)])


@router.get(
    "/evaluation-runs",
    response_model=list[EvaluationRunResponse],
)
def get_evaluation_runs(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return evaluation_run.get_all(db, offset=offset, limit=limit)


@router.get(
    "/evaluation-runs/{run_id}",
    response_model=EvaluationRunResponse,
)
def get_evaluation_run(
    run_id: int,
    db: Session = Depends(get_db),
):
    result = evaluation_run.get(db, run_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail="Evaluation run not found"
        )
    return result


@router.get(
    "/experiments/{experiment_id}/evaluation-runs",
    response_model=list[EvaluationRunResponse],
)
def get_runs_by_experiment(
    experiment_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if experiment.get(db, experiment_id) is None:
        raise HTTPException(
            status_code=404, detail="Experiment not found"
        )
    return evaluation_run.get_by_experiment(
        db, experiment_id, offset=offset, limit=limit
    )


@router.get(
    "/evaluation-runs/{run_id}/metrics",
    response_model=list[EvaluationMetricResponse],
)
def get_metrics_by_run(
    run_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if evaluation_run.get(db, run_id) is None:
        raise HTTPException(
            status_code=404, detail="Evaluation run not found"
        )
    return evaluation_metric.get_by_run(
        db, run_id, offset=offset, limit=limit
    )
