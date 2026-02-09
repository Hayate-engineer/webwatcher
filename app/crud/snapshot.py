import hashlib
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.snapshot import Snapshot

def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def get_latest_snapshot(db: Session, target_id: int) -> Snapshot | None:
    stmt = (
        select(Snapshot)
        .where(Snapshot.target_id == target_id)
        .order_by(Snapshot.id.desc())
        .limit(1)
    )
    return db.scalars(stmt).first()

def create_snapshot_with_diff(db: Session, target_id: int, value: str) -> Snapshot:
    new_hash = _sha256(value)
    prev = get_latest_snapshot(db, target_id)

    changed = False
    prev_id = None
    diff_summary = None

    if prev is not None:
        prev_id = prev.id
        if prev.value_hash != new_hash:
            changed = True
            diff_summary = "Value changed"

    obj = Snapshot(
        target_id=target_id,
        value=value,
        value_hash=new_hash,
        changed=changed,
        prev_snapshot_id=prev_id,
        diff_summary=diff_summary,
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
