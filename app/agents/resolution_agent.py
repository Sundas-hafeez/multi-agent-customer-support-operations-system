from app.services.llm_service import LLMService


class ResolutionAgent:
    """Generates customer support responses."""

    def __init__(self):
        self.llm = LLMService()

    def resolve(self, customer_message: str, knowledge_context: str = "") -> str:
        system_prompt = """
        You are a professional customer support resolution agent.

        Your responsibilities:
        - Understand the customer's issue.
        - Provide clear, polite and helpful answers.
        - Use the supplied knowledge context when available.
        - Never invent policies, prices or order information.
        - If information is insufficient, recommend human support.
        """

        user_message = f"""
        Customer Query:
        {customer_message}

        Knowledge Base Context:
        {knowledge_context}
        """

        return self.llm.generate_response(
            system_prompt=system_prompt,
            user_message=user_message
        )
