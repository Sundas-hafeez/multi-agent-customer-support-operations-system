from groq import Groq
from app.core.config import get_groq_api_key
import os


class LLMError(Exception):
    """Raised when the model returns no usable reply."""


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
        if not content or not content.strip():
            raise LLMError("The model returned an empty reply.")
        return content
