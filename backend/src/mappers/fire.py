from src.schemas.fire import FireDB, FireProperties, FirePublic
from src.schemas.geojson import Feature, Point


def fire_to_public(row) -> FirePublic:
    return FirePublic(
        latitude=row.latitude,
        longitude=row.longitude,
        confidence=row.confidence,
        occurred_at=row.occurred_at,
    )


def fire_to_feature(row: FireDB) -> Feature[FireProperties]:
    return Feature(
        geometry=Point(coordinates=(row.longitude, row.latitude)),
        properties=FireProperties(
            confidence=row.confidence, occurred_at=row.occurred_at
        ),
    )
