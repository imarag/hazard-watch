from geojson_pydantic import Feature, FeatureCollection
from sqlmodel import Session

from src.utils.geojson import to_feature, to_feature_collection

from .models import Earthquake
from .repository import find_earthquakes
from .schemas import EarthquakeProperties, EarthquakeQueryParams


def earthquake_to_feature(row: Earthquake) -> Feature:
    return to_feature(
        row.geom,
        EarthquakeProperties.model_validate(row, from_attributes=True),
    )


def get_earthquakes(
    session: Session, params: EarthquakeQueryParams
) -> FeatureCollection:
    rows = find_earthquakes(session, params)
    features = [earthquake_to_feature(row) for row in rows]
    return to_feature_collection(features)
