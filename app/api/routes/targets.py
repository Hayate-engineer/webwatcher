from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.target import TargetCreate, TargetRead, TargetUpdate
from app.crud.target import create_target, list_targets, get_target, update_target, delete_target

router = APIRouter(prefix="/targets", tags=["targets"])

@router.post("", response_model=TargetRead, status_code=status.HTTP_201_CREATED)
def create(data: TargetCreate, db: Session = Depends(get_db)):
    return create_target(db, data)

@router.get("", response_model=list[TargetRead])
def list_(db: Session = Depends(get_db)):
    return list_targets(db)

@router.get("/{target_id}", response_model=TargetRead)
def get_(target_id: int, db: Session = Depends(get_db)):
    obj = get_target(db, target_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Target not found")
    return obj

@router.patch("/{target_id}", response_model=TargetRead)
def patch(target_id: int, data: TargetUpdate, db: Session = Depends(get_db)):
    obj = get_target(db, target_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Target not found")
    return update_target(db, obj, data)

@router.delete("/{target_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_(target_id: int, db: Session = Depends(get_db)):
    obj = get_target(db, target_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Target not found")
    delete_target(db, obj)
    return None
