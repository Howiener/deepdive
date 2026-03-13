"""Decomposer Agent — breaks a broad research topic into focused sub-questions."""

import json

from llm import chat

SYSTEM_PROMPT = """You are a research strategist. Given a broad topic, break it down into 3-5 specific,
researchable sub-questions that together provide comprehensive coverage of the topic.

Rules:
- Each sub-question should be focused enough to research independently
- Together they should cover the topic from multiple angles (technical, practical, trends, challenges)
- Order them from foundational to advanced

Respond with ONLY a JSON array of strings. No markdown, no explanation.
Example: ["What is X?", "How does X compare to Y?", "What are current challenges in X?"]"""


def decompose(topic: str) -> list[str]:
    """Break a research topic into focused sub-questions."""
    response = chat(SYSTEM_PROMPT, f"Research topic: {topic}")

    # Parse JSON from response, handling potential markdown wrapping
    text = response.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    return json.loads(text)
