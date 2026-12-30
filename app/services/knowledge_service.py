from pathlib import Path


class KnowledgeService:
    """Loads customer support knowledge from a Markdown file."""

    def __init__(self):
        self.knowledge_file = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "knowledge_base.md"
        )

    def load_knowledge(self) -> str:
        if not self.knowledge_file.exists():
            raise FileNotFoundError(
                "Knowledge base file was not found."
            )

        return self.knowledge_file.read_text(encoding="utf-8")
