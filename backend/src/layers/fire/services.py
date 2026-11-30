from geojson_pydantic import Feature, FeatureCollection
from sqlmodel import Session

from src.utils.geojson import to_feature, to_feature_collection

from .models import Fire
from .repository import find_fires
from .schemas import FireProperties, FireQueryParams


def fire_to_feature(row: Fire) -> Feature:
    return to_feature(
        row.geom,
        FireProperties.model_validate(row, from_attributes=True),
    )


def get_fires(session: Session, params: FireQueryParams) -> FeatureCollection:
    rows = find_fires(session, params)
    features = [fire_to_feature(row) for row in rows]
    return to_feature_collection(features)
