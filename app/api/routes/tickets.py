# app/api/routes/tickets.py

from fastapi import APIRouter

router = APIRouter(
    prefix="/tickets",
    tags=["IT Support Tickets"]
)