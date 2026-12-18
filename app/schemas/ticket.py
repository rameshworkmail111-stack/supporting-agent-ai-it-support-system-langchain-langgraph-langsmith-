
# app/schemas/ticket.py

from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    employee_id: str
    category: str
    subject: str = Field(min_length=5)
    description: str = Field(min_length=10)
    priority: str = "Medium"


class TicketResponse(BaseModel):
    ticket_id: str
    employee_id: str
    category: str
    subject: str
    description: str
    priority: str
    status: str
