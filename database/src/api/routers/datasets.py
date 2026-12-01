
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.dependencies import get_db, get_current_user
from api.schemas.dataset import DatasetResponse
from database.crud import dataset


router = APIRouter(
    prefix="/datasets",
    tags=["Datasets"],
    dependencies=[Depends(get_current_user)],
)


@router.get("", response_model=list[DatasetResponse])
def get_datasets(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return dataset.get_all(db, offset=offset, limit=limit)


@router.get("/{dataset_id}", response_model=DatasetResponse)
def get_dataset(
    dataset_id: int,
    db: Session = Depends(get_db),
):
    result = dataset.get(db, dataset_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found",
        )

    return result
