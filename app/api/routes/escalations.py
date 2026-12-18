# app/api/routes/escalations.py

from fastapi import APIRouter

router = APIRouter(
    prefix="/escalations",
    tags=["IT Escalations"]
)