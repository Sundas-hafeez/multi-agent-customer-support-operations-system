import streamlit as st

from app.agents.supervisor_agent import SupervisorAgent
from app.services.knowledge_service import KnowledgeService
from app.models.ticket import SupportTicket


st.set_page_config(
    page_title="AI Customer Support Operations",
    page_icon="🎧",
    layout="centered"
)

st.title("AI Customer Support Operations System")
st.caption("Multi-Agent Customer Support Automation")


@st.cache_resource
def load_services():
    return SupervisorAgent(), KnowledgeService()


supervisor, knowledge_service = load_services()

st.subheader("Submit a Support Query")

customer_message = st.text_area(
    "Describe your issue",
    placeholder="Example: I need help with my recent order..."
)

if st.button("Submit Query"):
    if not customer_message.strip():
        st.warning("Please enter your issue first.")

    else:
        with st.spinner("Processing your request..."):
            try:
                knowledge = knowledge_service.load_knowledge()

                result = supervisor.handle_query(
                    customer_message,
                    knowledge
                )

                ticket = SupportTicket(
                    customer_message=customer_message,
                    category=result["category"],
                    priority=result["priority"],
                    status=result["status"],
                    response=result["response"],
                    classification_method=result["classification_method"]
                )

                st.success("Your support request has been processed.")

                st.write(f"**Ticket ID:** {ticket.ticket_id}")
                st.write(f"**Category:** {ticket.category}")
                st.write(f"**Priority:** {ticket.priority}")
                st.write(f"**Status:** {ticket.status}")
                st.write(
                    f"**Classification Method:** "
                    f"{ticket.classification_method}"
                )

                st.subheader("Agent Response")
                st.write(ticket.response)

            except Exception as error:
                st.error(f"Unable to process request: {error}")
