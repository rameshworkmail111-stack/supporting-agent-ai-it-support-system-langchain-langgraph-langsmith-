
# app/schemas/employee.py

from pydantic import BaseModel, EmailStr


class EmployeeResponse(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    department: str
    role: str
