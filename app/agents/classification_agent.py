import json
import logging
import re
from typing import Literal

from pydantic import BaseModel

from app.core.business_rules import normalize, requires_human
from app.services.llm_service import LLMService

logger = logging.getLogger(__name__)


def _words(expression: str) -> re.Pattern:
    """Match whole words only, so 'bug' does not match 'debugging'."""
    return re.compile(rf"\b({expression})\b")


# Order matters: the first match wins.
CATEGORY_PATTERNS = [
    ("complaint", _words("complaints?|complain|angry|unhappy|frustrated")),
    ("billing", _words(
        "refunds?|refunded|payments?|charged?|charges|billing")),
    ("technical", _words(
        "errors?|bugs?|crash(es|ed)?|not working|isn't working|"
        "doesn't work|log ?in|log into|sign ?in|password|hacked")),
    ("order", _words(
        "orders?(?! to\\b)|delivery|delivered|shipment|shipping|parcel")),
]

URGENT_PATTERN = _words("urgent(ly)?|asap|immediately")
NOT_URGENT_PATTERN = _words("(not|isn't) (very |that )?urgent")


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
        text = normalize(message)

        category = next(
            (
                name
                for name, pattern in CATEGORY_PATTERNS
                if pattern.search(text)
            ),
            "general",
        )

        urgency_text = NOT_URGENT_PATTERN.sub(" ", text)
        priority = (
            "high" if URGENT_PATTERN.search(urgency_text) else "medium"
        )

        escalation = requires_human(message, category, priority)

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

            # The model may wrap JSON in ``` fences or extra text.
            json_text = response[
                response.find("{"):response.rfind("}") + 1
            ]

            result = ClassificationResult.model_validate(
                {
                    **json.loads(json_text),
                    "classification_method": "groq_ai"
                }
            )

            # Enforce escalation business rules.
            if requires_human(message, result.category, result.priority):
                result.requires_escalation = True

            return result

        except Exception as error:
            # Log the error type only: no customer text or secrets.
            logger.warning(
                "Groq classification failed (%s); using fallback.",
                type(error).__name__,
            )
            return self._rule_based_classify(message)
