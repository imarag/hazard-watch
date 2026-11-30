from datetime import date
from uuid import UUID

from pydantic import BaseModel, NaiveDatetime, model_validator
from sqlmodel import Field, SQLModel

from src.schemas.base import VectorQueryParams
from src.utils.time import thirty_days_ago, today


class FireBase(SQLModel):
    source: str
    source_id: str
    confidence: int = Field(ge=0, le=100)
    frp: float | None = None
    occurred_at: NaiveDatetime


class FirePublic(FireBase):
    pass


class FireProperties(BaseModel):
    id: UUID
    confidence: int
    frp: float | None = None
    occurred_at: NaiveDatetime


class FireQueryParams(VectorQueryParams):
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)
    confidence: int = Field(default=0, ge=0, le=100)

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
