"""Finds the knowledge base sections that match a question (TF-IDF)."""
import math
import re
from collections import Counter

STOPWORDS = {
    "a", "an", "and", "are", "about", "be", "can", "do", "for", "how",
    "i", "if", "in", "is", "it", "my", "of", "on", "or", "should", "the",
    "to", "was", "with", "you", "your", "customer", "customers", "support",
}


def tokenize(text: str) -> list:
    words = re.findall(r"[a-z]+", text.lower())
    return [
        word[:-1] if len(word) > 3 and word.endswith("s") else word
        for word in words
        if word not in STOPWORDS
    ]


def split_sections(knowledge: str) -> list:
    """Return (title, text) for every '## ' section."""
    sections = []
    for block in re.split(r"^## ", knowledge, flags=re.MULTILINE)[1:]:
        title = block.splitlines()[0].strip()
        sections.append((title, "## " + block.strip()))
    return sections


class KnowledgeAgent:
    """Retrieval step of RAG: pick only the relevant sections."""

    def retrieve(self, query: str, knowledge: str, top_k: int = 2) -> list:
        sections = split_sections(knowledge)
        if not sections:
            return []

        documents = [Counter(tokenize(text)) for _, text in sections]
        total = len(documents)

        def vector(counts):
            return {
                word: count * (math.log(
                    (1 + total) / (1 + sum(word in d for d in documents))
                ) + 1)
                for word, count in counts.items()
            }

        def cosine(a, b):
            dot = sum(value * b.get(word, 0) for word, value in a.items())
            size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(
                sum(v * v for v in b.values())
            )
            return dot / size if size else 0

        query_vector = vector(Counter(tokenize(query)))
        scored = sorted(
            (
                (cosine(query_vector, vector(document)), section)
                for document, section in zip(documents, sections)
            ),
            key=lambda item: item[0],
            reverse=True,
        )

        return [section for score, section in scored[:top_k] if score > 0]
