from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()

from app.db.session import engine
from app.db.base import Base
from app.models import target, snapshot  # noqa: F401  (モデル読み込み＝テーブル定義登録)
from app.api.routes.targets import router as targets_router
from app.api.routes.runs import router as runs_router

# .env を読み込む（Webhook URL など）
load_dotenv()

app = FastAPI(title="WebWatcher", version="0.2.0")

# 起動時にテーブルを作る（MVP用。後でAlembicに移行）
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "WebWatcher is running. See /docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(targets_router)
app.include_router(runs_router)
