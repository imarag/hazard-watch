from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlmodel import Session

from src.core.db import engine
from src.core.layer import Layer
from src.registry import LAYERS
from src.schemas.base import VectorQueryParams


def get_layer(layer_id: str) -> Layer:
    layer = LAYERS.get(layer_id)
    if layer is None:
        raise HTTPException(404, f"Unknown layer '{layer_id}'")
    return layer


LayerDep = Annotated[Layer, Depends(get_layer)]


def get_layer_query(layer: LayerDep, request: Request) -> VectorQueryParams:
    return layer.query_model.model_validate(dict(request.query_params))


LayerQueryParamsDep = Annotated[VectorQueryParams, Depends(get_layer_query)]


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
