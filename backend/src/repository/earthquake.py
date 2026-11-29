from src.data import EARTHQUAKES_DATA
from src.schemas.earthquake import EarthquakeDB, EarthquakeParams


def fetch_earthquakes(params: EarthquakeParams) -> list[EarthquakeDB]:
    return [EarthquakeDB(**row) for row in EARTHQUAKES_DATA]
