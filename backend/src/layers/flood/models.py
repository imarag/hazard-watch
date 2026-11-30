from uuid import UUID

from geoalchemy2 import Geometry
from geoalchemy2.elements import WKBElement
from pydantic import ConfigDict
from sqlalchemy import CheckConstraint
from sqlmodel import Column, Field, Index, UniqueConstraint

from src.utils.auth import new_id

from .schemas import FloodBase


class Flood(FloodBase, table=True):
    __tablename__ = "floods"  # pyright: ignore[reportAssignmentType]
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="unique_flood_per_source"),
        CheckConstraint("severity BETWEEN 1 AND 3", name="ck_flood_severity"),
        Index("floods_occurred_at_idx", "occurred_at"),
    )
    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: UUID = Field(default_factory=new_id, primary_key=True)
    geom: WKBElement = Field(
        sa_column=Column(Geometry("POLYGON", srid=4326, spatial_index=True))
    )
