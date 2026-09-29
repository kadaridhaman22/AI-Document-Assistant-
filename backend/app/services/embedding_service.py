"""
Embedding service.

Loads a Sentence Transformers model once (singleton) and exposes helpers
to encode documents and queries into dense vectors.
"""

from typing import List
from functools import lru_cache

from sentence_transformers import SentenceTransformer

from app.config import settings


@lru_cache(maxsize=1)
def _get_model() -> SentenceTransformer:
    """
    Load and cache the Sentence Transformers model.

    The model is loaded only once per process to avoid reloading it
    on every request.
    """
    return SentenceTransformer(settings.embedding_model)


def embed_texts(texts: List[str]) -> List[List[float]]:
    """
    Encode a list of texts into embeddings.

    Args:
        texts: List of strings to embed.

    Returns:
        A list of embedding vectors (list of floats).
    """
    if not texts:
        return []

    model = _get_model()
    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    return embeddings.tolist()


def embed_query(query: str) -> List[float]:
    """
    Encode a single query string into an embedding vector.
    """
    return embed_texts([query])[0]