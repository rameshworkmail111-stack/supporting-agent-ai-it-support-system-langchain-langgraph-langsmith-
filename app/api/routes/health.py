
# app/api/routes/health.py

from fastapi import APIRouter

from app.core.config import settings


router = APIRouter(
    tags=["Health"]
)


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "environment": settings.APP_ENV,
    }
