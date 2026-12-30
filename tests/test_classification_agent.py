from app.agents.classification_agent import ClassificationAgent


def test_billing_query_classification():
    agent = ClassificationAgent()

    result = agent.classify("I need a refund for my payment")

    assert result.category == "billing"
    assert result.priority == "medium"


def test_order_query_classification():
    agent = ClassificationAgent()

    result = agent.classify("Where is my order?")

    assert result.category == "order"


def test_urgent_query_requires_escalation():
    agent = ClassificationAgent()

    result = agent.classify("This issue is urgent")

    assert result.priority == "high"
    assert result.requires_escalation is True


def test_complaint_requires_escalation():
    agent = ClassificationAgent()

    result = agent.classify("I am unhappy with your service")

    assert result.category == "complaint"
    assert result.requires_escalation is True
