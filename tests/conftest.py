import pytest


class OfflineLLM:
    def generate_response(self, system_prompt, user_message):
        raise RuntimeError("No real API calls in tests")


@pytest.fixture(autouse=True)
def no_real_sentiment_calls(monkeypatch):
    monkeypatch.setattr(
        "app.agents.sentiment_agent.LLMService", OfflineLLM
    )
