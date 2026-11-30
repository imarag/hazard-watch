from geoalchemy2 import WKBElement
from geoalchemy2.shape import to_shape
from geojson_pydantic import Feature, FeatureCollection
from geojson_pydantic.geometries import Geometry
from pydantic import BaseModel, TypeAdapter
from shapely.geometry import mapping

_geometry_adapter = TypeAdapter(Geometry)


def to_geometry(geom: WKBElement) -> Geometry:
    return _geometry_adapter.validate_python(mapping(to_shape(geom)))


def to_feature(geom: WKBElement, properties: BaseModel) -> Feature:
    return Feature(
        type="Feature",
        geometry=to_geometry(geom),
        properties=properties,
    )


def to_feature_collection(features: list[Feature]) -> FeatureCollection:
    return FeatureCollection(type="FeatureCollection", features=features)
