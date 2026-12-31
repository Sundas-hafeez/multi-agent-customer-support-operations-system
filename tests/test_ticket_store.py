from app.models.ticket import SupportTicket
from app.services.ticket_store import TicketStore


def make_ticket(status="escalated"):
    return SupportTicket(
        customer_message="I was charged twice",
        category="billing",
        priority="high",
        status=status,
    )


def test_escalated_ticket_waits_then_gets_approved(tmp_path):
    store = TicketStore(tmp_path / "t.db")
    ticket = make_ticket()
    store.save(ticket, "Draft reply")

    assert store.get(ticket.ticket_id)["review"] == "pending"
    assert store.approve(ticket.ticket_id, "Final reply") is True

    saved = store.get(ticket.ticket_id)
    assert saved["status"] == "resolved"
    assert saved["final_reply"] == "Final reply"


def test_ticket_cannot_be_decided_twice(tmp_path):
    store = TicketStore(tmp_path / "t.db")
    ticket = make_ticket()
    store.save(ticket)

    assert store.reject(ticket.ticket_id) is True
    assert store.approve(ticket.ticket_id, "Late reply") is False


def test_resolved_ticket_needs_no_review(tmp_path):
    store = TicketStore(tmp_path / "t.db")
    ticket = make_ticket("resolved")
    store.save(ticket)

    assert store.get(ticket.ticket_id)["review"] == "not_needed"
