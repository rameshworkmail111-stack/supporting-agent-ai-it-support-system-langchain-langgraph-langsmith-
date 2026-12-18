
# app/main.py

from fastapi import FastAPI

from app.core.config import settings

# Import API routers
from app.api.routes import (
    health,
    auth,
    chat,
    employees,
    devices,
    tickets,
    escalations,
)


# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="AI-Powered IT Employee Support System",
    version="1.0.0",
)


# Register API routers
routers = [
    health.router,
    auth.router,
    chat.router,
    employees.router,
    devices.router,
    tickets.router,
    escalations.router,
]

for router in routers:
    app.include_router(
        router,
        prefix=settings.API_V1_PREFIX,
    )


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to Supporting Agent API",
        "project": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "status": "Running",
    }
