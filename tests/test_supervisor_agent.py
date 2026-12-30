from app.agents.supervisor_agent import SupervisorAgent


class FakeLLMService:
    def generate_response(self, system_prompt, user_message):
        return "Your issue has been received and is being reviewed."


def test_supervisor_resolves_general_query(monkeypatch):
    monkeypatch.setattr(
        "app.agents.resolution_agent.LLMService",
        FakeLLMService
    )

    supervisor = SupervisorAgent()
    result = supervisor.handle_query("I have a general question.")

    assert result["category"] == "general"
    assert result["status"] == "resolved"
    assert "received" in result["response"]


def test_supervisor_escalates_urgent_query(monkeypatch):
    monkeypatch.setattr(
        "app.agents.resolution_agent.LLMService",
        FakeLLMService
    )

    supervisor = SupervisorAgent()
    result = supervisor.handle_query("This issue is urgent!")

    assert result["priority"] == "high"
    assert result["status"] == "escalated"
