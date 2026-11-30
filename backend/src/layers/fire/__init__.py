from src.core.layer import Layer

from .schemas import FireQueryParams
from .services import get_fires

layer = Layer(
    id="fires",
    name="Fire",
    kind="vector",
    query_model=FireQueryParams,
    get_features=get_fires,
)
