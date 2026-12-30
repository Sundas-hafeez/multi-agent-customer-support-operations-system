from pydantic import BaseModel
from typing import Literal


class ClassificationResult(BaseModel):
    category: Literal[
        "order",
        "billing",
        "technical",
        "general",
        "complaint"
    ]
    priority: Literal["low", "medium", "high"]
    requires_escalation: bool
    reason: str


class ClassificationAgent:
    """Classifies customer support queries."""

    def classify(self, message: str) -> ClassificationResult:
        text = message.lower()

        if any(word in text for word in ["refund", "payment", "charged", "billing"]):
            category = "billing"
        elif any(word in text for word in ["order", "delivery", "shipment"]):
            category = "order"
        elif any(word in text for word in ["error", "bug", "not working", "login"]):
            category = "technical"
        elif any(word in text for word in ["complaint", "angry", "unhappy"]):
            category = "complaint"
        else:
            category = "general"

        priority = "high" if any(
            word in text for word in ["urgent", "asap", "immediately"]
        ) else "medium"

        escalation = category == "complaint" or priority == "high"

        return ClassificationResult(
            category=category,
            priority=priority,
            requires_escalation=escalation,
            reason=f"Query classified as {category}."
        )
