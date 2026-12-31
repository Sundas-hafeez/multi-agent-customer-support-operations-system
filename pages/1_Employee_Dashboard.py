import hmac
import os

import streamlit as st

from app.services.ticket_store import TicketStore

st.set_page_config(page_title="Employee Dashboard", page_icon="🧑‍💼")
st.title("🧑‍💼 Employee Dashboard")


def configured_password() -> str:
    try:
        return st.secrets["DASHBOARD_PASSWORD"]
    except (KeyError, FileNotFoundError):
        return os.getenv("DASHBOARD_PASSWORD", "")


password = configured_password()
if not password:
    st.error("Dashboard is locked: DASHBOARD_PASSWORD is not configured.")
    st.stop()

entered = st.text_input("Password", type="password")
if not hmac.compare_digest(entered.encode(), password.encode()):
    if entered:
        st.error("Wrong password.")
    st.stop()

store = TicketStore()
tickets = store.list_all()
pending = [t for t in tickets if t["review"] == "pending"]

first, second, third = st.columns(3)
first.metric("Total", len(tickets))
second.metric("Pending", len(pending))
third.metric("High priority", sum(t["priority"] == "high" for t in tickets))

st.subheader("Waiting for approval")
if not pending:
    st.info("No pending tickets.")

for ticket in pending:
    key = ticket["ticket_id"]
    with st.container(border=True):
        st.markdown(f"**Ticket {key}**")
        st.caption(
            f"{ticket['category']} | {ticket['priority']} | "
            f"{ticket['sentiment']}"
        )
        st.text(ticket["customer_message"])
        reply = st.text_area(
            "Reply (AI draft, please review)",
            value=ticket["draft"],
            key=f"reply_{key}",
        )
        approve, reject = st.columns(2)
        if approve.button("Approve", key=f"ok_{key}", type="primary"):
            if reply.strip():
                store.approve(key, reply)
                st.rerun()
            st.warning("Write a reply first.")
        if reject.button("Reject", key=f"no_{key}"):
            store.reject(key)
            st.rerun()

st.subheader("All tickets")
if tickets:
    st.dataframe(
        [
            {
                name: t[name]
                for name in (
                    "ticket_id", "category", "priority", "status", "review"
                )
            }
            for t in tickets
        ],
        hide_index=True,
    )
