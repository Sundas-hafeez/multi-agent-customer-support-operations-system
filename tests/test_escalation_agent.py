from app.agents.escalation_agent import EscalationAgent


def test_high_priority_requires_escalation():
    agent = EscalationAgent()

    result = agent.should_escalate("high", False)

    assert result is True


def test_normal_priority_does_not_require_escalation():
    agent = EscalationAgent()

    result = agent.should_escalate("medium", False)

    assert result is False


def test_existing_escalation_flag_is_respected():
    agent = EscalationAgent()

    result = agent.should_escalate("low", True)

    assert result is True
