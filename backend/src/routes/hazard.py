from typing import Annotated

from fastapi import APIRouter, Query

from src.schemas.earthquake import EarthquakeParams, EarthquakeProperties
from src.schemas.fire import FireParams, FireProperties
from src.schemas.flood import FloodParams, FloodProperties
from src.schemas.geojson import FeatureCollection
from src.services.hazard import get_earthquakes, get_fires, get_floods

router = APIRouter(tags=["hazards"])


@router.get("/earthquakes")
def search_earthquakes(
    params: Annotated[EarthquakeParams, Query()],
) -> FeatureCollection[EarthquakeProperties]:
    return get_earthquakes(params)


@router.get("/fires")
def search_fires(
    params: Annotated[FireParams, Query()],
) -> FeatureCollection[FireProperties]:
    return get_fires(params)


@router.get("/floods")
def search_floods(
    params: Annotated[FloodParams, Query()],
) -> FeatureCollection[FloodProperties]:
    return get_floods(params)
