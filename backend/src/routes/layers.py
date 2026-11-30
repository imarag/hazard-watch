from fastapi import APIRouter

from src.dependencies import LayerDep, LayerQueryParamsDep, SessionDep

router = APIRouter(tags=["hazards"])


@router.get("/{layer_id}")  # noqa: FAST003
def layer_detail(layer: LayerDep):
    return {
        "id": layer.id,
        "name": layer.name,
        "kind": layer.kind,
        "query_schema": layer.query_model.model_json_schema(),
    }


@router.get("/{layer_id}/features")  # noqa: FAST003
def layer_features(
    layer: LayerDep, query_params: LayerQueryParamsDep, session: SessionDep
):
    return layer.get_features(session, query_params)
