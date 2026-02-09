import os
import httpx

def notify_change(*, target_id: int, url: str, value: str, diff_summary: str | None = None) -> None:
    webhook = os.getenv("NOTIFY_WEBHOOK_URL")
    if not webhook:
        return

    text = (
        f"🚨 *WebWatcher* 変更を検知しました\n"
        f"- target_id: {target_id}\n"
        f"- url: {url}\n"
        f"- value: {value}\n"
    )
    if diff_summary:
        text += f"- diff: {diff_summary}\n"

    payload = {"text": text}

    try:
        with httpx.Client(timeout=10.0) as client:
            client.post(webhook, json=payload)
    except Exception:
        # 通知失敗で監視本体を落とさない
        pass
