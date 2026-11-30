from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from src.dependencies import SessionDep

router = APIRouter(tags=["health"])


@router.get("/")
def health() -> dict[str, str]:
    """Liveness: the app is running."""
    return {"status": "ok"}


@router.get("/db")
def health_db(session: SessionDep) -> dict[str, str]:
    try:
        session.exec(text("SELECT 1"))
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"database unavailable: {str(e)}")
    return {"status": "ok"}
