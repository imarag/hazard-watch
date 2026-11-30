from src.core.layer import Layer

from .schemas import FloodQueryParams
from .services import get_floods

layer = Layer(
    id="floods",
    name="Flood",
    kind="vector",
    query_model=FloodQueryParams,
    get_features=get_floods,
)
