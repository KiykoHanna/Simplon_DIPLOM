
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.tracking import TrackingResultResponse
from database.crud import tracking_result


router = APIRouter(tags=["Tracking Results"], dependencies=[Depends(get_current_user)],)


@router.get(
    "/tracking-results",
    response_model=list[TrackingResultResponse],
)
def get_tracking_results(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return tracking_result.get_all(
        db,
        offset=offset,
        limit=limit,
    )


@router.get(
    "/tracking-results/{result_id}",
    response_model=TrackingResultResponse,
)
def get_tracking_result(
    result_id: int,
    db: Session = Depends(get_db),
):
    result = tracking_result.get(db, result_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Tracking result not found",
        )

    return result


@router.get(
    "/tracking-results/by-experiment/{experiment_id}",
    response_model=list[TrackingResultResponse],
)
def get_results_by_experiment(
    experiment_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return tracking_result.get_by_experiment(
        db,
        experiment_id,
        offset=offset,
        limit=limit,
    )


@router.get(
    "/tracking-results/by-sequence/{sequence_id}",
    response_model=list[TrackingResultResponse],
)
def get_results_by_sequence(
    sequence_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return tracking_result.get_by_sequence(
        db,
        sequence_id,
        offset=offset,
        limit=limit,
    )


@router.get(
    "/tracking-results/by-experiment/{experiment_id}/track/{track_id}",
    response_model=list[TrackingResultResponse],
)
def get_results_by_track(
    experiment_id: int,
    track_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return tracking_result.get_by_track(
        db,
        experiment_id,
        track_id,
        offset=offset,
        limit=limit,
    )
