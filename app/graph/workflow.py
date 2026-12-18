# Native Python Workflow - Supporting Agent

from app.agents.nodes import (
    classify_issue,
    retrieve_and_answer,
    escalate_security_issue,
)


def run_support_agent(query: str) -> dict:
    """Execute the IT support workflow without LangGraph."""

    if not query or not query.strip():
        raise ValueError("Employee query cannot be empty.")

    state = {
        "query": query.strip(),
    }

    # Step 1: Classify the employee's issue
    state.update(classify_issue(state))

    # Step 2: Route based on issue classification
    if state.get("requires_escalation"):
        state.update(escalate_security_issue(state))
    else:
        state.update(retrieve_and_answer(state))

    return state