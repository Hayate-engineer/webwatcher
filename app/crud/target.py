from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.target import Target
from app.schemas.target import TargetCreate, TargetUpdate

def create_target(db: Session, data: TargetCreate) -> Target:
    obj = Target(
        name=data.name,
        url=str(data.url),
        enabled=data.enabled,
        interval_seconds=data.interval_seconds,
        selector=data.selector,
        extract_type=data.extract_type,
        timeout_seconds=data.timeout_seconds,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def list_targets(db: Session) -> list[Target]:
    stmt = select(Target).order_by(Target.id.desc())
    return list(db.scalars(stmt).all())

def get_target(db: Session, target_id: int) -> Target | None:
    stmt = select(Target).where(Target.id == target_id)
    return db.scalars(stmt).first()

def update_target(db: Session, obj: Target, data: TargetUpdate) -> Target:
    # data.model_dump(exclude_unset=True) により、送られた項目だけ更新
    patch = data.model_dump(exclude_unset=True)
    if "url" in patch and patch["url"] is not None:
        patch["url"] = str(patch["url"])

    for k, v in patch.items():
        setattr(obj, k, v)

    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

def delete_target(db: Session, obj: Target) -> None:
    db.delete(obj)
    db.commit()
