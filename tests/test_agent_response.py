from app.models.agent_response import AgentResponse


def test_agent_response_creation():
    result = AgentResponse(
        category="billing",
        priority="high",
        status="escalated",
        response="Your issue has been forwarded to human support.",
        reason="Billing issue requires review.",
        ticket_id="TKT12345",
        classification_method="groq_ai"
    )

    assert result.category == "billing"
    assert result.priority == "high"
    assert result.status == "escalated"
    assert result.ticket_id == "TKT12345"
    assert result.classification_method == "groq_ai"
