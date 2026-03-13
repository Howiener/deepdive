"""Synthesizer Agent — combines research findings into a cohesive report."""

from llm import chat

SYSTEM_PROMPT = """You are a senior research editor. Given multiple research findings on a topic,
synthesize them into a single cohesive, well-structured report.

Format the report as markdown with:
- A compelling title
- An executive summary (2-3 sentences)
- Main sections with clear headings (one per sub-topic)
- A "Key Takeaways" section with bullet points
- A "Further Research" section suggesting 2-3 open questions

Write in a clear, professional tone. Connect ideas across sections — don't just concatenate findings.
The report should read as a unified document, not a collection of separate answers."""


def synthesize(topic: str, findings: dict[str, str]) -> str:
    """Synthesize multiple research findings into a cohesive report."""
    sections = []
    for question, finding in findings.items():
        sections.append(f"### Question: {question}\n\n{finding}")

    prompt = (
        f"Original research topic: {topic}\n\n"
        f"Research findings from multiple investigations:\n\n"
        + "\n\n---\n\n".join(sections)
        + "\n\nSynthesize these findings into a cohesive research report."
    )
    return chat(SYSTEM_PROMPT, prompt)
