
# app/main.py

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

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


# Frontend directory
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
 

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


# Serve frontend static assets
app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static",
)


# Serve React frontend
@app.get("/", include_in_schema=False)
def frontend():
    return FileResponse(FRONTEND_DIR / "index.html")
