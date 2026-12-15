from fastapi import APIRouter, HTTPException

from app.core.config import get_settings
from app.core.database import get_client

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict:
    """Is the API process running? Does not touch the database."""
    settings = get_settings()
    return {"status": "ok", "app": settings.app_name, "environment": settings.environment}


@router.get("/health/db")
async def health_db() -> dict:
    """Is MongoDB reachable?"""
    try:
        await get_client().admin.command("ping")
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Database unreachable") from exc
    return {"status": "ok", "database": "reachable"}
