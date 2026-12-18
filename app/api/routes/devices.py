# app/api/routes/devices.py

from fastapi import APIRouter

router = APIRouter(
    prefix="/devices",
    tags=["Devices"]
)