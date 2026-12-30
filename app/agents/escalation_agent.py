class EscalationAgent:
    """Handles support queries that need human attention."""

    def should_escalate(self, priority: str, requires_escalation: bool) -> bool:
        return priority == "high" or requires_escalation

    def create_escalation_note(self, customer_message: str, reason: str) -> str:
        return (
            "Human support is required.\n"
            f"Customer Issue: {customer_message}\n"
            f"Reason: {reason}"
        )
