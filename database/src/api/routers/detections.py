from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.detection import (
    DetectionResponse,
    DetectionSetResponse,
)
from database.crud import detection, detection_set, sequence


router = APIRouter(tags=["Detections"], dependencies=[Depends(get_current_user)])


@router.get(
    "/detections",
    response_model=list[DetectionResponse],
)
def get_detections(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return detection.get_all(db, offset=offset, limit=limit)


@router.get(
    "/detections/{detection_id}",
    response_model=DetectionResponse,
)
def get_detection(
    detection_id: int,
    db: Session = Depends(get_db),
):
    result = detection.get(db, detection_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Detection not found",
        )

    return result


@router.get(
    "/detection-sets/by-sequence/{sequence_id}",
    response_model=list[DetectionSetResponse],
)
def get_detection_sets_by_sequence(
    sequence_id: int,
    db: Session = Depends(get_db),
):
    if sequence.get(db, sequence_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Sequence not found",
        )

    return detection_set.get_by_sequence(db, sequence_id)


@router.get(
    "/detection-sets/{detection_set_id}/detections",
    response_model=list[DetectionResponse],
)
def get_detections_by_set(
    detection_set_id: int,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if detection_set.get(db, detection_set_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Detection set not found",
        )

    return detection.get_by_set(
        db,
        detection_set_id,
        offset=offset,
        limit=limit,
    )