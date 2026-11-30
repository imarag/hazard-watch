from uuid import UUID

from geoalchemy2 import Geometry
from geoalchemy2.elements import WKBElement
from pydantic import ConfigDict
from sqlmodel import Column, Field, Index, UniqueConstraint

from src.utils.auth import new_id

from .schemas import EarthquakeBase


class Earthquake(EarthquakeBase, table=True):
    __tablename__ = "earthquakes"  # pyright: ignore[reportAssignmentType]
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="unique_earthquake_per_source"),
        Index("earthquakes_occurred_at_idx", "occurred_at"),
    )
    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: UUID = Field(default_factory=new_id, primary_key=True)
    geom: WKBElement = Field(
        sa_column=Column(
            Geometry("POINT", srid=4326, spatial_index=True), nullable=False
        )
    )
