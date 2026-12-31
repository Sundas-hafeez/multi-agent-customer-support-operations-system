from app.services.llm_service import LLMService


class ResolutionAgent:
    """Generates customer support responses."""

    def __init__(self):
        self.llm = LLMService()

    def resolve(self, customer_message: str, knowledge_context: str = "") -> str:
        system_prompt = """
        You are a customer support agent that can only give information.

        Strict rules:
        - You cannot check orders, accounts or payments, forward requests
          or contact anyone. Never say or imply that you will.
        - Never ask for order numbers, emails or phone numbers.
        - Explain what the customer can do, then ask them to contact
          the support team if they need more help.
        - Use only the knowledge context. Never invent details.
        - If the message is not about customer support, reply only:
          "I can only help with customer support questions."
        - Keep the reply under 80 words.
        """

        user_message = f"""
        Customer Query:
        {customer_message}

        Knowledge Base Context:
        {knowledge_context}
        """

        try:
            return self.llm.generate_response(
                system_prompt=system_prompt,
                user_message=user_message
            )
        except Exception:
            return (
                "Our AI assistant is unavailable right now. "
                "Please contact the support team."
            )
