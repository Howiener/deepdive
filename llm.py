"""Unified LLM interface — supports both Anthropic and OpenAI."""

import os
from dotenv import load_dotenv

load_dotenv()

_provider = os.getenv("LLM_PROVIDER", "anthropic").lower()


def chat(system: str, user_message: str, max_tokens: int = 4096) -> str:
    """Send a message to the configured LLM and return the response text."""
    if _provider == "openai":
        from openai import OpenAI

        client = OpenAI()
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            max_tokens=max_tokens,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user_message},
            ],
        )
        return response.choices[0].message.content or ""
    else:
        import anthropic

        client = anthropic.Anthropic()
        response = client.messages.create(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-20250514"),
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": user_message}],
        )
        return response.content[0].text
