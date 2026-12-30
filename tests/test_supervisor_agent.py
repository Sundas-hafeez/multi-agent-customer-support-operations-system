import json

from app.agents.supervisor_agent import SupervisorAgent


class FakeClassifierLLM:
    def generate_response(self, system_prompt, user_message):
        if "urgent" in user_message.lower():
            return json.dumps({
                "category": "technical",
                "priority": "high",
                "requires_escalation": True,
                "reason": "Urgent technical issue."
            })

        return json.dumps({
            "category": "general",
            "priority": "medium",
            "requires_escalation": False,
            "reason": "General customer question."
        })


class FakeResolutionLLM:
    def generate_response(self, system_prompt, user_message):
        return "Your issue has been received and is being reviewed."


def configure_fake_services(monkeypatch):
    monkeypatch.setattr(
        "app.agents.classification_agent.LLMService",
        FakeClassifierLLM
    )

    monkeypatch.setattr(
        "app.agents.resolution_agent.LLMService",
        FakeResolutionLLM
    )


def test_supervisor_resolves_general_query(monkeypatch):
    configure_fake_services(monkeypatch)

    supervisor = SupervisorAgent()
    result = supervisor.handle_query("I have a general question.")

    assert result["category"] == "general"
    assert result["status"] == "resolved"
    assert result["classification_method"] == "groq_ai"
    assert "received" in result["response"]


def test_supervisor_escalates_urgent_query(monkeypatch):
    configure_fake_services(monkeypatch)

    supervisor = SupervisorAgent()
    result = supervisor.handle_query("This issue is urgent!")

    assert result["priority"] == "high"
    assert result["status"] == "escalated"
    assert result["classification_method"] == "groq_ai"
