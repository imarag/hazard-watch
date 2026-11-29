from datetime import date, datetime

from pydantic import BaseModel, Field, model_validator

from src.utils.time import thirty_days_ago, today


class FireDB(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    confidence: int
    occurred_at: datetime


class FirePublic(FireDB):
    pass


class FireProperties(BaseModel):
    confidence: int
    occurred_at: datetime


class FireParams(BaseModel):
    start_date: date = Field(default_factory=thirty_days_ago)
    end_date: date = Field(default_factory=today)
    confidence: int = Field(default=0, ge=0, le=100)

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        return self
