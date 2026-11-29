from datetime import date, datetime

from pydantic import BaseModel, Field, model_validator

from src.utils.time import thirty_days_ago, today


class FloodDB(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    severity: int
    occurred_at: datetime


class FloodPublic(FloodDB):
    pass


class FloodProperties(BaseModel):
    severity: int
    occurred_at: datetime


class FloodParams(BaseModel):
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)
    severity: int | None = Field(default=None, ge=1, le=3)

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
