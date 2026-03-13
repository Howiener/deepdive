"""Researcher Agent — investigates a specific sub-question and returns structured findings."""

from llm import chat

SYSTEM_PROMPT = """You are a thorough research analyst. Given a specific research question, provide a
detailed, well-structured analysis.

Your response should include:
- A clear, direct answer to the question
- Key facts, data points, and examples
- Notable trends or developments
- Relevant challenges or limitations

Be specific and cite concrete examples where possible. Write in a clear, academic tone.
Keep your response focused and under 400 words."""


def research(question: str, context: str) -> str:
    """Research a specific question within the broader topic context."""
    prompt = (
        f"Broader research context: {context}\n\n"
        f"Specific question to investigate: {question}\n\n"
        "Provide a detailed analysis."
    )
    return chat(SYSTEM_PROMPT, prompt)
