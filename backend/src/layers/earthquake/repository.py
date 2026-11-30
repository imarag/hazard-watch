from datetime import datetime, time, timedelta

from geoalchemy2.functions import ST_Intersects, ST_MakeEnvelope
from sqlmodel import Session, select

from .models import Earthquake
from .schemas import EarthquakeQueryParams


def find_earthquakes(
    session: Session, query: EarthquakeQueryParams
) -> list[Earthquake]:
    b = query.bbox
    envelope = ST_MakeEnvelope(b.min_lon, b.min_lat, b.max_lon, b.max_lat, 4326)
    start = datetime.combine(query.start_date, time.min)
    end = datetime.combine(query.end_date + timedelta(days=1), time.min)

    stmt = select(Earthquake).where(
        ST_Intersects(Earthquake.geom, envelope),
        Earthquake.magnitude >= query.min_magnitude,
        Earthquake.magnitude <= query.max_magnitude,
        Earthquake.depth_km >= query.min_depth,
        Earthquake.depth_km <= query.max_depth,
        Earthquake.occurred_at >= start,
        Earthquake.occurred_at < end,
    )
    return list(session.exec(stmt))
