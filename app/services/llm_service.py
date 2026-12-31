from groq import Groq
from app.core.config import get_groq_api_key
import os


class LLMService:
    """Shared Groq LLM service for all agents."""

    def __init__(self):
        self.client = None
        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        )

    def generate_response(self, system_prompt: str, user_message: str) -> str:
        if self.client is None:
            self.client = Groq(api_key=get_groq_api_key())

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
        )

        content = response.choices[0].message.content
        return content or "I could not generate a response. Please contact human support."
