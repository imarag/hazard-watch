from datetime import date, datetime

from pydantic import BaseModel, Field, model_validator

from src.utils.time import thirty_days_ago, today


class EarthquakeDB(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    magnitude: float
    depth: float
    occurred_at: datetime


class EarthquakePublic(EarthquakeDB):
    pass


class EarthquakeProperties(BaseModel):
    magnitude: float
    depth: float
    occurred_at: datetime


class EarthquakeParams(BaseModel):
    min_magnitude: float = Field(default=1, ge=1, le=10)
    max_magnitude: float = Field(default=10, ge=1, le=10)
    min_depth: float = Field(default=0, ge=0, le=1000)
    max_depth: float = Field(default=1000, ge=0, le=1000)
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)

    @model_validator(mode="after")
    def check_ranges(self):
        if self.min_magnitude > self.max_magnitude:
            raise ValueError("min_magnitude must not be greater than max_magnitude")
        if self.min_depth > self.max_depth:
            raise ValueError("min_depth must not be greater than max_depth")
        return self

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
