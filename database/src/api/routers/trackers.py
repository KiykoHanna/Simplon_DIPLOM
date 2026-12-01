
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.tracker import TrackerResponse
from database.crud.experiment import tracker

router = APIRouter(tags=["Trackers"],  dependencies=[Depends(get_current_user)],)


@router.get(
    "/trackers",
    response_model=list[TrackerResponse],
)
def get_trackers(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return tracker.get_all(db, offset=offset, limit=limit)


@router.get(
    "/trackers/{tracker_id}",
    response_model=TrackerResponse,
)
def get_tracker(
    tracker_id: int,
    db: Session = Depends(get_db),
):
    result = tracker.get(db, tracker_id)
    if result is None:
        raise HTTPException(
            status_code=404, detail="Tracker not found"
        )
    return result
