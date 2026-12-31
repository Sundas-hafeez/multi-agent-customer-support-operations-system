import logging

import streamlit as st

from app.agents.supervisor_agent import SupervisorAgent
from app.services.knowledge_service import KnowledgeService
from app.models.ticket import SupportTicket
from app.services.ticket_store import TicketStore

st.set_page_config(page_title="AI Customer Support", page_icon="🎧")


@st.cache_resource
def load_services():
    return SupervisorAgent(), KnowledgeService()


def set_query(text):
    st.session_state.query = text


with st.sidebar:
    st.header("🤖 Agents")
    st.markdown(
        "🧭 **Supervisor:** routes the query\n\n"
        "🏷️ **Classification:** category and priority\n\n"
        "😊 **Sentiment:** mood and urgency\n\n"
        "📚 **Knowledge:** finds relevant information\n\n"
        "💬 **Resolution:** answers safe questions\n\n"
        "🚨 **Escalation:** flags serious issues"
    )

st.title("🎧 AI Customer Support")
st.caption("Multi-agent support system powered by Groq")

examples = {
    "📦 Track order": "How can I track my order?",
    "💳 Billing": "I was charged twice. This is urgent!",
    "🔐 Login": "I cannot log in to my account.",
}
for column, (label, text) in zip(st.columns(3), examples.items()):
    column.button(label, on_click=set_query, args=(text,))

message = st.text_area("How can we help you?", key="query", max_chars=1000)

if st.button("Submit Query", type="primary"):
    if not message.strip():
        st.warning("Please enter your issue first.")
    else:
        try:
            with st.spinner("Agents are working..."):
                supervisor, knowledge = load_services()
                result = supervisor.handle_query(
                    message, knowledge.load_knowledge()
                )
                ticket = SupportTicket(
                    customer_message=message,
                    category=result["category"],
                    priority=result["priority"],
                    status=result["status"],
                    sentiment=result["sentiment"],
                    response=result["response"],
                    classification_method=result["classification_method"],
                )
                TicketStore().save(ticket, result["draft"])

            with st.container(border=True):
                st.subheader(f"🎫 Ticket {ticket.ticket_id}")
                first, second, third, fourth = st.columns(4)
                first.metric("Category", ticket.category.title())
                second.metric("Priority", ticket.priority.title())
                third.metric("Status", ticket.status.title())
                fourth.metric("Sentiment", ticket.sentiment.title())

                if ticket.status == "escalated":
                    st.warning(ticket.response, icon="🚨")
                elif ticket.status == "open":
                    st.info(ticket.response, icon="ℹ️")
                else:
                    st.success(ticket.response, icon="✅")

                st.caption(f"Classified by: {ticket.classification_method}")
                if result["sources"]:
                    st.caption("Sources: " + ", ".join(result["sources"]))
        except Exception:
            logging.exception("Query failed")
            st.error("Something went wrong. Please try again later.")

with st.expander("🔎 Check ticket status"):
    ticket_id = st.text_input("Ticket ID").strip()
    if ticket_id:
        saved = TicketStore().get(ticket_id)
        if saved is None:
            st.warning("Ticket not found.")
        elif saved["review"] == "approved":
            st.success("Reply from our support team:")
            st.text(saved["final_reply"])
        else:
            st.info(f"Status: {saved['status'].title()}")
