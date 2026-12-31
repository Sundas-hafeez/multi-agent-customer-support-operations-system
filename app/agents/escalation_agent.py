class EscalationAgent:
    """Handles support queries that need human attention."""

    def should_escalate(self, priority: str, requires_escalation: bool) -> bool:
        return priority == "high" or requires_escalation

    def create_escalation_note(self, customer_message: str, reason: str) -> str:
        return (
            "We're sorry for the trouble. Your issue needs review by a "
            "human support agent. Please save your ticket ID and use "
            "'Check ticket status' to read the reply."
        )
