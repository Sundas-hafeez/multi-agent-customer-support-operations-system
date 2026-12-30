from app.models.ticket import SupportTicket


def test_ticket_creation():
    ticket = SupportTicket(
        customer_message="I need help with my order",
        category="order",
        priority="medium"
    )

    assert ticket.customer_message == "I need help with my order"
    assert ticket.category == "order"
    assert ticket.priority == "medium"
    assert ticket.status == "open"


def test_ticket_generates_unique_ids():
    ticket_one = SupportTicket(
        customer_message="First issue",
        category="general",
        priority="low"
    )

    ticket_two = SupportTicket(
        customer_message="Second issue",
        category="general",
        priority="low"
    )

    assert ticket_one.ticket_id != ticket_two.ticket_id
