from geojson_pydantic import Feature, FeatureCollection
from sqlmodel import Session

from src.utils.geojson import to_feature, to_feature_collection

from .models import Flood
from .repository import find_floods
from .schemas import FloodProperties, FloodQueryParams


def flood_to_feature(row: Flood) -> Feature:
    return to_feature(
        row.geom,
        FloodProperties.model_validate(row, from_attributes=True),
    )


def get_floods(session: Session, params: FloodQueryParams) -> FeatureCollection:
    rows = find_floods(session, params)
    features = [flood_to_feature(row) for row in rows]
    return to_feature_collection(features)
