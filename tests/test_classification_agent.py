from unittest.mock import MagicMock

from app.agents.classification_agent import ClassificationAgent


def test_groq_classification(monkeypatch):
    mock_llm = MagicMock()
    mock_llm.generate_response.return_value = """
    {
        "category": "billing",
        "priority": "medium",
        "requires_escalation": false,
        "reason": "Customer asked about payment."
    }
    """

    monkeypatch.setattr(
        "app.agents.classification_agent.LLMService",
        lambda: mock_llm
    )

    agent = ClassificationAgent()
    result = agent.classify("I need help with my payment")

    assert result.category == "billing"
    assert result.priority == "medium"
    assert result.classification_method == "groq_ai"


def test_urgent_issue_requires_escalation(monkeypatch):
    mock_llm = MagicMock()
    mock_llm.generate_response.return_value = """
    {
        "category": "technical",
        "priority": "high",
        "requires_escalation": false,
        "reason": "Urgent technical issue."
    }
    """

    monkeypatch.setattr(
        "app.agents.classification_agent.LLMService",
        lambda: mock_llm
    )

    agent = ClassificationAgent()
    result = agent.classify("My system is not working urgently")

    assert result.requires_escalation is True


def test_rule_based_fallback(monkeypatch):
    mock_llm = MagicMock()
    mock_llm.generate_response.side_effect = Exception("API unavailable")

    monkeypatch.setattr(
        "app.agents.classification_agent.LLMService",
        lambda: mock_llm
    )

    agent = ClassificationAgent()
    result = agent.classify("I need a refund")

    assert result.category == "billing"
    assert result.classification_method == "rule_based_fallback"


def test_empty_message_rejected(monkeypatch):
    mock_llm = MagicMock()

    monkeypatch.setattr(
        "app.agents.classification_agent.LLMService",
        lambda: mock_llm
    )

    agent = ClassificationAgent()

    try:
        agent.classify("   ")
        assert False, "Expected ValueError"
    except ValueError:
        assert True
