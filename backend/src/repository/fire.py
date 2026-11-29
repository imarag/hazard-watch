from src.data import FIRES_DATA
from src.schemas.fire import FireDB, FireParams


def fetch_fires(params: FireParams) -> list[FireDB]:
    return [FireDB(**row) for row in FIRES_DATA]
