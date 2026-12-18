from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.graph.workflow import run_support_agent

router = APIRouter(
    prefix="/chat",
    tags=["AI Support Chat"],
)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    conversation_history: list[ChatMessage] = Field(
        default_factory=list,
        max_length=10,
    )


@router.post("/")
def chat(request: ChatRequest):
    try:
        result = run_support_agent(
        request.query,
        conversation_history=[
        message.model_dump()
        for message in request.conversation_history
        ],
        )
        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="The support agent encountered an error. Please try again.",
        )