"""
LLM service.

Thin wrapper around an OpenAI-compatible chat completion API
(Groq, OpenAI, OpenRouter, ...).

The provider can be changed by editing three environment variables:
    LLM_API_KEY
    LLM_MODEL
    LLM_BASE_URL
"""

from typing import List, Dict

from openai import OpenAI

from app.config import settings


# ---------------------------------------------------------------------------
# Client (singleton)
# ---------------------------------------------------------------------------
_client: OpenAI | None = None


def _get_client() -> OpenAI:
    """Lazily create the OpenAI-compatible client."""
    global _client

    if _client is None:
        if not settings.llm_api_key:
            raise RuntimeError(
                "LLM_API_KEY is not set. "
                "Please add it to the backend/.env file."
            )

        _client = OpenAI(
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
        )

    return _client


# ---------------------------------------------------------------------------
# Prompt building
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are an AI assistant that answers questions strictly based on the provided document context.

Rules:
1. Use ONLY the information contained in the CONTEXT section below.
2. If the answer cannot be found in the context, respond exactly with:
   "I couldn't find this information in the uploaded document."
3. Do NOT invent, assume, or use any outside knowledge.
4. Answer in the same language as the user's question.
5. Be concise, clear, and factual.
"""


def _build_context(sources: List[Dict]) -> str:
    """Format the retrieved sources into a readable context block."""
    if not sources:
        return ""

    parts = []
    for i, src in enumerate(sources, start=1):
        parts.append(
            f"[Source {i} | Page {src['page']}]\n{src['content']}"
        )

    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def generate_answer(question: str, sources: List[Dict]) -> str:
    """
    Generate a grounded answer using the retrieved sources as context.

    Args:
        question: The user's question.
        sources: Retrieved chunks (with page + content).

    Returns:
        The LLM-generated answer as a string.
    """
    if not sources:
        return "I couldn't find this information in the uploaded document."

    context = _build_context(sources)

    user_prompt = (
        f"CONTEXT:\n{context}\n\n"
        f"QUESTION: {question}\n\n"
        f"ANSWER:"
    )

    client = _get_client()

    response = client.chat.completions.create(
        model=settings.llm_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
        max_tokens=800,
    )

    answer = response.choices[0].message.content
    return (answer or "").strip()