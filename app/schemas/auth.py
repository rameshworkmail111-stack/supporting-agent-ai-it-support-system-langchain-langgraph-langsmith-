
# app/schemas/auth.py

from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_role: str


class LoginEmployee(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    role: str
