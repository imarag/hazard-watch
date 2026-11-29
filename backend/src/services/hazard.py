from src.mappers.earthquake import earthquake_to_feature
from src.mappers.fire import fire_to_feature
from src.mappers.flood import flood_to_feature
from src.repository.earthquake import fetch_earthquakes
from src.repository.fire import fetch_fires
from src.repository.flood import fetch_floods
from src.schemas.earthquake import EarthquakeParams, EarthquakeProperties
from src.schemas.fire import FireParams, FireProperties
from src.schemas.flood import FloodParams, FloodProperties
from src.schemas.geojson import FeatureCollection


def get_earthquakes(
    params: EarthquakeParams,
) -> FeatureCollection[EarthquakeProperties]:
    rows = fetch_earthquakes(params)
    return FeatureCollection(features=[earthquake_to_feature(row) for row in rows])


def get_fires(params: FireParams) -> FeatureCollection[FireProperties]:
    rows = fetch_fires(params)
    return FeatureCollection(features=[fire_to_feature(row) for row in rows])


def get_floods(params: FloodParams) -> FeatureCollection[FloodProperties]:
    rows = fetch_floods(params)
    return FeatureCollection(features=[flood_to_feature(row) for row in rows])
