from datetime import datetime
from pydantic import BaseModel, Field, HttpUrl

class TargetBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    url: HttpUrl

    enabled: bool = True
    interval_seconds: int = Field(3600, ge=10, le=60 * 60 * 24)

    selector: str | None = None
    extract_type: str = Field("text", max_length=50)
    timeout_seconds: int = Field(10, ge=1, le=120)

class TargetCreate(TargetBase):
    pass

class TargetUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=200)
    url: HttpUrl | None = None

    enabled: bool | None = None
    interval_seconds: int | None = Field(None, ge=10, le=60 * 60 * 24)

    selector: str | None = None
    extract_type: str | None = Field(None, max_length=50)
    timeout_seconds: int | None = Field(None, ge=1, le=120)

class TargetRead(TargetBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
