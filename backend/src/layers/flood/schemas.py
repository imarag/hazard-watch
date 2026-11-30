from datetime import date
from uuid import UUID

from pydantic import BaseModel, NaiveDatetime, model_validator
from sqlmodel import Field, SQLModel

from src.schemas.base import VectorQueryParams
from src.utils.time import thirty_days_ago, today


class FloodBase(SQLModel):
    source: str
    source_id: str
    severity: int = Field(ge=1, le=3)
    name: str | None = None
    occurred_at: NaiveDatetime


class FloodPublic(FloodBase):
    pass


class FloodProperties(BaseModel):
    id: UUID
    severity: int
    name: str | None = None
    occurred_at: NaiveDatetime


class FloodQueryParams(VectorQueryParams):
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)
    severity: int | None = Field(default=None, ge=1, le=3)

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
