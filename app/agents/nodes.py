from app.graph.state import SupportAgentState
from app.rag.rag_pipeline import generate_rag_response


SECURITY_KEYWORDS = [
    "hacked",
    "phishing",
    "ransomware",
    "malware",
    "data breach",
    "suspicious login",
    "unauthorized access",
    "stolen password",
    "account compromised",
    "security incident",
]


def classify_issue(state: SupportAgentState) -> dict:
    query = state["query"].lower()

    if any(word in query for word in SECURITY_KEYWORDS):
        return {
            "category": "security",
            "priority": "critical",
            "requires_escalation": True,
        }

    categories = {
        "networking": ["wifi", "wi-fi", "internet", "network", "vpn", "dns"],
        "hardware": ["laptop", "desktop", "keyboard", "mouse", "monitor", "printer", "battery"],
        "software": ["install", "installation", "software", "update", "application error"],
        "access": ["login", "password", "permission", "access", "mfa"],
    }

    category = "general"

    for name, keywords in categories.items():
        if any(word in query for word in keywords):
            category = name
            break

    return {
        "category": category,
        "priority": "normal",
        "requires_escalation": False,
    }


def retrieve_and_answer(state: SupportAgentState) -> dict:
    """Retrieve knowledge and generate a context-aware response."""

    result = generate_rag_response(
        query=state["query"],
        conversation_history=state.get("conversation_history", []),
    )

    return {
        "answer": result["answer"],
        "retrieved_sources": result["sources"],
        "status": "awaiting_employee_confirmation",
    }


def escalate_security_issue(state: SupportAgentState) -> dict:
    return {
        "answer": (
            "Your issue may involve an IT security incident. "
            "Please stop interacting with suspicious links or files. "
            "Do not share passwords or MFA codes. "
            "Contact the IT Security team immediately through "
            "your organization's approved reporting channel. "
            "This issue requires human investigation."
        ),
        "retrieved_sources": [],
        "status": "escalation_required",
        "requires_escalation": True,
    }