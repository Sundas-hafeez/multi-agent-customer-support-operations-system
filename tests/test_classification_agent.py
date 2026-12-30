from unittest.mock import MagicMock

from app.agents.classification_agent import ClassificationAgent


def test_groq_classification():
    agent = ClassificationAgent()
    agent.llm = MagicMock()

    agent.llm.generate_response.return_value = """
    {
        "category": "billing",
        "priority": "medium",
        "requires_escalation": false,
        "reason": "Customer asked about payment."
    }
    """

    result = agent.classify("I need help with my payment")

    assert result.category == "billing"
    assert result.priority == "medium"
    assert result.classification_method == "groq_ai"


def test_urgent_issue_requires_escalation():
    agent = ClassificationAgent()
    agent.llm = MagicMock()

    agent.llm.generate_response.return_value = """
    {
        "category": "technical",
        "priority": "high",
        "requires_escalation": false,
        "reason": "Urgent technical issue."
    }
    """

    result = agent.classify("My system is not working urgently")

    assert result.requires_escalation is True


def test_rule_based_fallback():
    agent = ClassificationAgent()
    agent.llm = MagicMock()
    agent.llm.generate_response.side_effect = Exception("API unavailable")

    result = agent.classify("I need a refund")

    assert result.category == "billing"
    assert result.classification_method == "rule_based_fallback"


def test_empty_message_rejected():
    agent = ClassificationAgent()

    try:
        agent.classify("   ")
        assert False, "Expected ValueError"
    except ValueError:
        assert True
