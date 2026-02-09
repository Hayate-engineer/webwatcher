from datetime import datetime
from pydantic import BaseModel

class SnapshotRead(BaseModel):
    id: int
    target_id: int
    value: str
    value_hash: str

    changed: bool
    prev_snapshot_id: int | None = None
    diff_summary: str | None = None

    created_at: datetime

    class Config:
        from_attributes = True
