
# Phase 2 - Task 12: Protected employee APIs

from fastapi import APIRouter, Depends

from app.core.dependencies import (
    get_current_employee,
    require_roles,
)
from app.schemas.employee import EmployeeResponse
from app.database.json_store import get_records

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
)


@router.get("/me", response_model=EmployeeResponse)
def get_my_profile(
    current_employee: dict = Depends(get_current_employee),
):
    """Return the profile of the logged-in employee."""

    return current_employee


@router.get("/directory")
def get_employee_directory(
    current_employee: dict = Depends(
        require_roles("it_engineer", "admin")
    ),
):
    """Allow IT engineers and admins to view the employee directory."""

    employees = get_records("employees")

    return [
        {
            "employee_id": employee["employee_id"],
            "full_name": employee["full_name"],
            "email": employee["email"],
            "department": employee["department"],
            "role": employee["role"],
        }
        for employee in employees
    ]
