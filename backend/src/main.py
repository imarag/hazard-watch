from fastapi import FastAPI

from src.routes import hazard

app = FastAPI(title="Hazard Watch")

app.include_router(hazard.router, prefix="/api")
