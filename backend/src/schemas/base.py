from pydantic import BaseModel, ConfigDict, Field, field_validator


class BBox(BaseModel):
    min_lon: float = Field(ge=-180, le=180)
    min_lat: float = Field(ge=-90, le=90)
    max_lon: float = Field(ge=-180, le=180)
    max_lat: float = Field(ge=-90, le=90)


class VectorQueryParams(BaseModel):
    model_config = ConfigDict(extra="forbid")
    bbox: BBox

    @field_validator("bbox", mode="before")
    @classmethod
    def parse_bbox(cls, v):
        if isinstance(v, str):
            parts = [float(p) for p in v.split(",")]
            return BBox(
                min_lon=parts[0], min_lat=parts[1], max_lon=parts[2], max_lat=parts[3]
            )
        return v
