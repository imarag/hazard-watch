from src.schemas.flood import FloodDB, FloodProperties, FloodPublic
from src.schemas.geojson import Feature, Point


def flood_to_public(row) -> FloodPublic:
    return FloodPublic(
        latitude=row.latitude,
        longitude=row.longitude,
        severity=row.severity,
        occurred_at=row.occurred_at,
    )


def flood_to_feature(row: FloodDB) -> Feature[FloodProperties]:
    return Feature(
        geometry=Point(coordinates=(row.longitude, row.latitude)),
        properties=FloodProperties(severity=row.severity, occurred_at=row.occurred_at),
    )
