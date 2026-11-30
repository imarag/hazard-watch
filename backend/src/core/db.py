from sqlalchemy import text
from sqlmodel import SQLModel, create_engine

from src.core.settings import settings

engine = create_engine(settings.database_url)


def create_db_and_tables() -> None:
    import src.registry  # noqa: F401

    with engine.begin() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))

    SQLModel.metadata.create_all(engine)
