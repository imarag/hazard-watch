from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal


@dataclass(frozen=True)
class Layer:
    id: str
    name: str
    kind: Literal["vector"]
    query_model: Any
    get_features: Callable[..., Any]
