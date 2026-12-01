
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.benchmark_tracker import BenchmarkTrackerResponse
from api.schemas.benchmark_result import BenchmarkResultResponse
from database.crud.benchmark import (
    benchmark_tracker,
    benchmark_result,
)

router = APIRouter(tags=["Benchmarks"], dependencies=[Depends(get_current_user)],)


@router.get(
    "/benchmark-trackers",
    response_model=list[BenchmarkTrackerResponse],
)
def get_benchmark_trackers(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return benchmark_tracker.get_all(db, offset=offset, limit=limit)


@router.get(
    "/benchmark-trackers/{tracker_id}",
    response_model=BenchmarkTrackerResponse,
)
def get_benchmark_tracker(
    tracker_id: int,
    db: Session = Depends(get_db),
):
    result = benchmark_tracker.get(db, tracker_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail="Benchmark tracker not found"
        )
    return result


@router.get(
    "/benchmark-results",
    response_model=list[BenchmarkResultResponse],
)
def get_benchmark_results(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return benchmark_result.get_all(db, offset=offset, limit=limit)


@router.get(
    "/benchmark-trackers/{tracker_id}/results",
    response_model=list[BenchmarkResultResponse],
)
def get_results_by_tracker(
    tracker_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if benchmark_tracker.get(db, tracker_id) is None:
        raise HTTPException(
            status_code=404, detail="Benchmark tracker not found"
        )
    return benchmark_result.get_by_tracker(
        db, tracker_id, offset=offset, limit=limit
    )


@router.get(
    "/benchmark-results/by-benchmark/{benchmark_name}",
    response_model=list[BenchmarkResultResponse],
)
def get_results_by_benchmark(
    benchmark_name: str,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return benchmark_result.get_by_benchmark(
        db, benchmark_name, offset=offset, limit=limit
    )


@router.get(
    "/benchmark-results/by-dataset/{dataset_name}",
    response_model=list[BenchmarkResultResponse],
)
def get_results_by_dataset(
    dataset_name: str,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return benchmark_result.get_by_dataset(
        db, dataset_name, offset=offset, limit=limit
    )


@router.get(
    "/benchmark-results/by-metric/{metric_name}",
    response_model=list[BenchmarkResultResponse],
)
def get_results_by_metric(
    metric_name: str,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return benchmark_result.get_by_metric(
        db, metric_name, offset=offset, limit=limit
    )
