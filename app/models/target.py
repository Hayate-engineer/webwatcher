from datetime import datetime
from sqlalchemy import String, Integer, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class Target(Base):
    __tablename__ = "targets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(200), nullable=False)
    url: Mapped[str] = mapped_column(String(2000), nullable=False)

    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    interval_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=3600)

    # CSS セレクタ（例: "#price"）: Phase3で使う
    selector: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # "text" / "html" / "hash" など（まずは text で固定でもOK）
    extract_type: Mapped[str] = mapped_column(String(50), nullable=False, default="text")

    timeout_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=10)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
