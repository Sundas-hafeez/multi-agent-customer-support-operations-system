import json
from typing import Literal

from pydantic import BaseModel, ValidationError

from app.services.llm_service import LLMService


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
    classification_method: Literal[
        "groq_ai",
        "rule_based_fallback"
    ]


class ClassificationAgent:
    """Hybrid AI and rule-based customer query classifier."""

    def __init__(self):
        self.llm = LLMService()

    def _rule_based_classify(self, message: str) -> ClassificationResult:
        text = message.lower()

        if any(word in text for word in [
            "refund", "payment", "charged", "billing"
        ]):
            category = "billing"

        elif any(word in text for word in [
            "order", "delivery", "shipment"
        ]):
            category = "order"

        elif any(word in text for word in [
            "error", "bug", "not working", "login"
        ]):
            category = "technical"

        elif any(word in text for word in [
            "complaint", "angry", "unhappy"
        ]):
            category = "complaint"

        else:
            category = "general"

        priority = (
            "high"
            if any(word in text for word in [
                "urgent", "asap", "immediately"
            ])
            else "medium"
        )

        escalation = (
            category == "complaint" or priority == "high"
        )

        return ClassificationResult(
            category=category,
            priority=priority,
            requires_escalation=escalation,
            reason=f"Rule-based classification: {category}.",
            classification_method="rule_based_fallback"
        )

    def classify(self, message: str) -> ClassificationResult:
        if not message.strip():
            raise ValueError("Customer message cannot be empty.")

        system_prompt = """
        You are an expert customer support classification agent.

        Classify the customer's message.

        Return ONLY valid JSON with these fields:
        {
            "category": "order | billing | technical | general | complaint",
            "priority": "low | medium | high",
            "requires_escalation": true,
            "reason": "Short explanation"
        }

        Rules:
        - Choose exactly one valid category.
        - Choose priority based on urgency and impact.
        - Escalate serious complaints and urgent issues.
        - Never invent customer or order information.
        """

        try:
            response = self.llm.generate_response(
                system_prompt=system_prompt,
                user_message=message
            )

            result = ClassificationResult.model_validate(
                {
                    **json.loads(response),
                    "classification_method": "groq_ai"
                }
            )

            # Enforce escalation business rules.
            if result.priority == "high" or result.category == "complaint":
                result.requires_escalation = True

            return result

        except (Exception):
            return self._rule_based_classify(message)
