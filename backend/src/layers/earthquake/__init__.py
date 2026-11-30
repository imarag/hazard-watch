from src.core.layer import Layer

from .schemas import EarthquakeQueryParams
from .services import get_earthquakes

layer = Layer(
    id="earthquakes",
    name="Earthquake",
    kind="vector",
    query_model=EarthquakeQueryParams,
    get_features=get_earthquakes,
)
