from datetime import timedelta

from geoalchemy2.functions import ST_Intersects, ST_MakeEnvelope
from sqlmodel import Session, select

from .models import Flood
from .schemas import FloodQueryParams


def find_floods(session: Session, query: FloodQueryParams) -> list[Flood]:
    b = query.bbox
    envelope = ST_MakeEnvelope(b.min_lon, b.min_lat, b.max_lon, b.max_lat, 4326)

    stmt = select(Flood).where(
        ST_Intersects(Flood.geom, envelope),
        Flood.occurred_at >= query.start_date,
        Flood.occurred_at < query.end_date + timedelta(days=1),
    )
    if query.severity is not None:
        stmt = stmt.where(Flood.severity == query.severity)

    return list(session.exec(stmt))
