from src.layers import earthquake, fire, flood

LAYERS = {layer.id: layer for layer in [earthquake.layer, flood.layer, fire.layer]}
