from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
from uuid import uuid4


class SupportTicket(BaseModel):
    """Structured customer support ticket."""

    ticket_id: str = Field(default_factory=lambda: str(uuid4())[:8])

    customer_message: str

    category: Literal[
        "order",
        "billing",
        "technical",
        "general",
        "complaint"
    ]

    priority: Literal["low", "medium", "high"]

    status: Literal["open", "resolved", "escalated"] = "open"

    response: str = ""

    sentiment: Literal["positive", "neutral", "negative"] = "neutral"

    classification_method: Literal[
        "groq_ai",
        "rule_based_fallback"
    ] = "rule_based_fallback"

    created_at: datetime = Field(default_factory=datetime.now)
