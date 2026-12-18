
# Phase 2 - Task 11: Authentication API

from fastapi import APIRouter, HTTPException, status

from app.schemas.auth import LoginRequest, TokenResponse
from app.database.json_store import get_records
from app.core.security import verify_password, create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest):

    employees = get_records("employees")

    employee = next(
        (
            item for item in employees
            if item["email"].lower() == request.email.lower()
        ),
        None,
    )

    if not employee or not employee.get("password_hash"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    if not employee.get("is_active", False):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive",
        )

    if not verify_password(
        request.password,
        employee["password_hash"],
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        employee_id=employee["employee_id"],
        role=employee["role"],
        email=employee["email"],
    )

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_role=employee["role"],
    )
