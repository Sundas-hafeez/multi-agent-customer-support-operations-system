from app.agents.classification_agent import ClassificationAgent
from app.agents.resolution_agent import (
    UNAVAILABLE_MESSAGE,
    ResolutionAgent,
    ResolutionUnavailable,
)
from app.agents.escalation_agent import EscalationAgent
from app.agents.knowledge_agent import KnowledgeAgent
from app.agents.sentiment_agent import SentimentAgent

PRIORITY_RANK = {"low": 0, "medium": 1, "high": 2}


class SupervisorAgent:
    """Coordinates customer support agents."""

    def __init__(self):
        self.classifier = ClassificationAgent()
        self.resolver = ResolutionAgent()
        self.escalation = EscalationAgent()
        self.sentiment = SentimentAgent()
        self.knowledge = KnowledgeAgent()

    def handle_query(self, customer_message: str, knowledge_context: str = ""):
        classification = self.classifier.classify(customer_message)

        mood = self.sentiment.analyze(customer_message)
        # The stricter of the two agents decides the priority.
        priority = max(
            classification.priority,
            mood.priority,
            key=PRIORITY_RANK.get,
        )
        sections = self.knowledge.retrieve(
            f"{customer_message} {classification.category}",
            knowledge_context
        )
        sources = [title for title, _ in sections]
        context = "\n\n".join(text for _, text in sections)
        draft = ""

        if self.escalation.should_escalate(
            priority,
            classification.requires_escalation
        ):
            response = self.escalation.create_escalation_note(
                customer_message,
                classification.reason
            )
            status = "escalated"
            # A draft for the employee; the customer does not see it yet.
            try:
                draft = self.resolver.resolve(customer_message, context)
            except ResolutionUnavailable:
                draft = ""
        else:
            try:
                response = self.resolver.resolve(customer_message, context)
                status = "resolved"
            except ResolutionUnavailable:
                response = UNAVAILABLE_MESSAGE
                status = "open"

        return {
            "category": classification.category,
            "priority": priority,
            "sentiment": mood.sentiment,
            "sources": sources,
            "draft": draft,
            "status": status,
            "response": response,
            "reason": classification.reason,
            "classification_method": classification.classification_method,
        }
