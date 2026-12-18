from typing import TypedDict, Optional, Any


class SupportAgentState(TypedDict, total=False):
    query: str
    category: str
    priority: str
    retrieved_sources: list[dict[str, Any]]
    answer: str
    status: str
    requires_escalation: bool