
# app/schemas/chat.py

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    employee_id: str
    message: str = Field(min_length=3)


class ChatResponse(BaseModel):
    conversation_id: str
    category: str
    priority: str
    response: str
    ticket_created: bool = False
