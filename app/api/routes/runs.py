from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.crud.target import get_target
from app.crud.snapshot import create_snapshot_with_diff
from app.services.fetcher import fetch_html
from app.services.extractor import extract_value
from app.services.notifier import notify_change
from app.schemas.snapshot import SnapshotRead

router = APIRouter(prefix="/targets", tags=["runs"])


@router.post("/{target_id}/run", response_model=SnapshotRead)
def run_target(target_id: int, db: Session = Depends(get_db)):
    target = get_target(db, target_id)
    if target is None:
        raise HTTPException(status_code=404, detail="Target not found")

    # ① HTML取得（失敗理由をHTTPエラーとして返す）
    try:
        html = fetch_html(target.url, target.timeout_seconds)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"fetch_html failed: {e}")

    # ② 抽出（失敗理由をHTTPエラーとして返す）
    try:
        value = extract_value(html, target.selector)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"extract_value failed: {e}")

    if value is None or str(value).strip() == "":
        raise HTTPException(status_code=422, detail="extract_value returned empty value")

    # ③ 保存＋diff
    snapshot = create_snapshot_with_diff(db, target_id=target.id, value=str(value))

    # ④ changed のときだけ通知
    if snapshot.changed:
        notify_change(
            target_id=target.id,
            url=target.url,
            value=snapshot.value,
            diff_summary=snapshot.diff_summary,
        )

    return snapshot