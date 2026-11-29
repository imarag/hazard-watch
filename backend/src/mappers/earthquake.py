from src.schemas.earthquake import EarthquakeDB, EarthquakeProperties, EarthquakePublic
from src.schemas.geojson import Feature, Point


def earthquake_to_public(row) -> EarthquakePublic:
    return EarthquakePublic(
        latitude=row.latitude,
        longitude=row.longitude,
        magnitude=row.magnitude,
        depth=row.depth,
        occurred_at=row.occurred_at,
    )


def earthquake_to_feature(row: EarthquakeDB) -> Feature[EarthquakeProperties]:
    return Feature(
        geometry=Point(coordinates=(row.longitude, row.latitude)),
        properties=EarthquakeProperties(
            magnitude=row.magnitude, depth=row.depth, occurred_at=row.occurred_at
        ),
    )
