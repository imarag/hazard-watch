from typing import Literal

from pydantic import BaseModel


class Point(BaseModel):
    type: Literal["Point"] = "Point"
    coordinates: tuple[float, float]  # [longitude, latitude]


class Feature[P: BaseModel](BaseModel):
    type: Literal["Feature"] = "Feature"
    geometry: Point
    properties: P


class FeatureCollection[P: BaseModel](BaseModel):
    type: Literal["FeatureCollection"] = "FeatureCollection"
    features: list[Feature[P]]
