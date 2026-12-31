from app.agents.classification_agent import ClassificationAgent
from app.agents.resolution_agent import (
    UNAVAILABLE_MESSAGE,
    ResolutionAgent,
    ResolutionUnavailable,
)
from app.agents.escalation_agent import EscalationAgent


class SupervisorAgent:
    """Coordinates customer support agents."""

    def __init__(self):
        self.classifier = ClassificationAgent()
        self.resolver = ResolutionAgent()
        self.escalation = EscalationAgent()

    def handle_query(self, customer_message: str, knowledge_context: str = ""):
        classification = self.classifier.classify(customer_message)

        if self.escalation.should_escalate(
            classification.priority,
            classification.requires_escalation
        ):
            response = self.escalation.create_escalation_note(
                customer_message,
                classification.reason
            )
            status = "escalated"
        else:
            try:
                response = self.resolver.resolve(
                    customer_message,
                    knowledge_context
                )
                status = "resolved"
            except ResolutionUnavailable:
                response = UNAVAILABLE_MESSAGE
                status = "open"

        return {
            "category": classification.category,
            "priority": classification.priority,
            "status": status,
            "response": response,
            "reason": classification.reason,
            "classification_method": classification.classification_method,
        }
