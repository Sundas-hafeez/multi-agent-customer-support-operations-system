import pytest

from app.agents.classification_agent import ClassificationAgent
from app.agents.supervisor_agent import SupervisorAgent


class BrokenLLM:
    def generate_response(self, system_prompt, user_message):
        raise RuntimeError("API unavailable")


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    for module in ("classification_agent", "resolution_agent"):
        monkeypatch.setattr(f"app.agents.{module}.LLMService", BrokenLLM)


@pytest.mark.parametrize("message, category, escalate", [
    ("I cannot log in to my account.", "technical", False),
    ("I am angry about my order", "complaint", True),
    ("I was charged twice", "billing", True),
    ("This is not urgent", "general", False),
    ("I want to talk in order to learn", "general", False),
    ("My account was hacked", "technical", True),
    ("How can I track my order?", "order", False),
])
def test_fallback_rules(message, category, escalate):
    result = ClassificationAgent()._rule_based_classify(message)

    assert result.category == category
    assert result.requires_escalation is escalate


def test_status_is_open_when_ai_is_unavailable():
    result = SupervisorAgent().handle_query("How can I track my order?")

    assert result["status"] == "open"
