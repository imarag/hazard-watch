from datetime import timedelta

from geoalchemy2.functions import ST_Intersects, ST_MakeEnvelope
from sqlmodel import Session, select

from .models import Fire
from .schemas import FireQueryParams


def find_fires(session: Session, query: FireQueryParams) -> list[Fire]:
    b = query.bbox
    envelope = ST_MakeEnvelope(b.min_lon, b.min_lat, b.max_lon, b.max_lat, 4326)

    stmt = select(Fire).where(
        ST_Intersects(Fire.geom, envelope),
        Fire.confidence >= query.confidence,
        Fire.occurred_at >= query.start_date,
        Fire.occurred_at < query.end_date + timedelta(days=1),
    )
    return list(session.exec(stmt))
