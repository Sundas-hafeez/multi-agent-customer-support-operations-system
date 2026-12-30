from app.services.knowledge_service import KnowledgeService


def test_knowledge_base_loads_successfully():
    service = KnowledgeService()

    knowledge = service.load_knowledge()

    assert isinstance(knowledge, str)
    assert len(knowledge) > 0


def test_knowledge_base_contains_support_categories():
    service = KnowledgeService()

    knowledge = service.load_knowledge()

    assert "Order Support" in knowledge
    assert "Billing Support" in knowledge
    assert "Technical Support" in knowledge
