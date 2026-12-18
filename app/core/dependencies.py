
# Phase 2 - Task 12: JWT verification and role-based authorization

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from app.core.config import settings
from app.database.json_store import get_records

bearer_scheme = HTTPBearer()


def get_current_employee(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
    """Verify JWT and return the authenticated employee."""

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )

        employee_id = payload.get("sub")

        if not employee_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token",
            )

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired authentication token",
        )

    employees = get_records("employees")

    employee = next(
        (
            item for item in employees
            if item["employee_id"] == employee_id
        ),
        None,
    )

    if not employee or not employee.get("is_active", False):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Employee account not found or inactive",
        )

    return employee


def require_roles(*allowed_roles: str):
    """Restrict access to specified employee roles."""

    def role_checker(
        current_employee: dict = Depends(get_current_employee),
    ):
        if current_employee["role"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to access this resource",
            )

        return current_employee

    return role_checker
