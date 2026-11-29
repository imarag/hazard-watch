from src.data import FLOODS_DATA
from src.schemas.flood import FloodDB, FloodParams


def fetch_floods(params: FloodParams) -> list[FloodDB]:
    return [FloodDB(**row) for row in FLOODS_DATA]
