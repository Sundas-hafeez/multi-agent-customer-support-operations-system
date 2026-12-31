from app.agents.knowledge_agent import KnowledgeAgent
from app.agents.sentiment_agent import SentimentAgent
from app.services.knowledge_service import KnowledgeService


def test_negative_urgent_message():
    result = SentimentAgent().analyze("I am very angry, fix this urgently")

    assert result.sentiment == "negative"
    assert result.priority == "high"


def test_neutral_message():
    result = SentimentAgent().analyze("How can I track my order?")

    assert result.sentiment == "neutral"
    assert result.priority == "low"


def test_retrieves_billing_section():
    knowledge = KnowledgeService().load_knowledge()

    sections = KnowledgeAgent().retrieve("refund for a payment", knowledge)

    assert sections[0][0] == "Billing Support"


def test_no_match_returns_nothing():
    knowledge = KnowledgeService().load_knowledge()

    assert KnowledgeAgent().retrieve("pizza recipe", knowledge) == []
