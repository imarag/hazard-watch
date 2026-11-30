import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

print(sys.path)

from geoalchemy2 import WKTElement
from sqlmodel import Session, select

from src.core.db import create_db_and_tables, engine
from src.layers.earthquake.models import Earthquake
from src.layers.fire.models import Fire
from src.layers.flood.models import Flood
from src.scripts.data import EARTHQUAKES_DATA, FIRES_DATA, FLOODS_DATA


def with_geom(row: dict) -> dict:
    return {**row, "geom": WKTElement(row["geom"], srid=4326)}


def seed() -> None:
    create_db_and_tables()
    with Session(engine) as session:
        for model, data in [
            (Earthquake, EARTHQUAKES_DATA),
            (Fire, FIRES_DATA),
            (Flood, FLOODS_DATA),
        ]:
            if session.exec(select(model)).first() is not None:
                print(f"{model.__tablename__}: already has data, skipping")
                continue
            session.add_all([model(**with_geom(row)) for row in data])
            session.commit()
            print(f"{model.__tablename__}: inserted {len(data)} rows")


if __name__ == "__main__":
    seed()
