from datetime import date
from uuid import UUID

from pydantic import BaseModel, NaiveDatetime, model_validator
from sqlmodel import Field, SQLModel

from src.schemas.base import VectorQueryParams
from src.utils.time import thirty_days_ago, today


class EarthquakeBase(SQLModel):
    source: str
    source_id: str
    magnitude: float
    depth_km: float
    occurred_at: NaiveDatetime
    place: str | None = None


class EarthquakePublic(EarthquakeBase):
    pass


class EarthquakeProperties(BaseModel):
    id: UUID
    magnitude: float
    depth_km: float
    occurred_at: NaiveDatetime
    place: str | None = None


class EarthquakeQueryParams(VectorQueryParams):
    min_magnitude: float = Field(default=1, ge=1, le=10)
    max_magnitude: float = Field(default=10, ge=1, le=10)
    min_depth: float = Field(default=-10, ge=-10, le=1000)
    max_depth: float = Field(default=1000, ge=-10, le=1000)
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)

    @model_validator(mode="after")
    def check_ranges(self):
        if self.min_magnitude > self.max_magnitude:
            raise ValueError("min_magnitude must not be greater than max_magnitude")
        if self.min_depth > self.max_depth:
            raise ValueError("min_depth must not be greater than max_depth")
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
