from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.graph.workflow import run_support_agent

router = APIRouter(
    prefix="/chat",
    tags=["AI Support Chat"],
)


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)


@router.post("/")
def chat(request: ChatRequest):
    try:
        result = run_support_agent(request.query)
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