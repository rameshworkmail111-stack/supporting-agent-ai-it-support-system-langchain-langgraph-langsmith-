# app/api/routes/chat.py

from fastapi import APIRouter

router = APIRouter(
    prefix="/chat",
    tags=["AI Support Chat"]
)