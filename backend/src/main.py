from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.core.db import create_db_and_tables
from src.routes import health, layers


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()  # runs once at startup
    yield
    # code after yield runs at shutdown


app = FastAPI(title="Hazard Watch")

app.include_router(layers.router, prefix="/api/layers")
app.include_router(health.router, prefix="/api/health")
app.include_router(health.router, prefix="/api/auth")
