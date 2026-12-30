from pydantic import BaseModel
from typing import Literal


class AgentResponse(BaseModel):
    """Standard response returned by support agents."""

    category: Literal[
        "order",
        "billing",
        "technical",
        "general",
        "complaint"
    ]
    priority: Literal["low", "medium", "high"]
    status: Literal["resolved", "escalated"]
    response: str
    reason: str
    ticket_id: str = ""
    classification_method: Literal[
        "groq_ai",
        "rule_based_fallback"
    ] = "rule_based_fallback"
