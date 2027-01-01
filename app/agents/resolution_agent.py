import logging

from app.services.llm_service import LLMService

logger = logging.getLogger(__name__)

UNAVAILABLE_MESSAGE = (
    "Our AI assistant is unavailable right now. "
    "Please contact the support team."
)


class ResolutionUnavailable(Exception):
    """Raised when no AI answer could be produced."""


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
        - Only suggest steps written in the knowledge context.
        - Never mention a website, policy, link, phone number or time
          frame unless it is written in the knowledge context.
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
        except Exception as error:
            logger.warning(
                "Resolution failed (%s).", type(error).__name__
            )
            raise ResolutionUnavailable from error
