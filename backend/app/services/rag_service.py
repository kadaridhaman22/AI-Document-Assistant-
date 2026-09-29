"""
RAG service.

Handles storage and semantic retrieval of document chunks in ChromaDB.
"""

from typing import List, Dict
import os

import chromadb
from chromadb.config import Settings as ChromaSettings

from app.config import settings
from app.services.embedding_service import embed_texts, embed_query


# ---------------------------------------------------------------------------
# ChromaDB client (singleton)
# ---------------------------------------------------------------------------
_client = None
_collection = None


def _get_collection():
    """Lazily create the ChromaDB persistent client and collection."""
    global _client, _collection

    if _collection is None:
        os.makedirs(settings.chroma_db_path, exist_ok=True)

        _client = chromadb.PersistentClient(
            path=settings.chroma_db_path,
            settings=ChromaSettings(anonymized_telemetry=False),
        )

        _collection = _client.get_or_create_collection(
            name=settings.chroma_collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    return _collection


# ---------------------------------------------------------------------------
# Storage
# ---------------------------------------------------------------------------
def reset_collection() -> None:
    """
    Delete and recreate the collection.

    Called before each new PDF upload so that queries only target the
    current document.
    """
    global _client, _collection

    if _client is None:
        _get_collection()

    try:
        _client.delete_collection(settings.chroma_collection_name)
    except Exception:
        pass

    _collection = _client.get_or_create_collection(
        name=settings.chroma_collection_name,
        metadata={"hnsw:space": "cosine"},
    )


def store_chunks(chunks: List[Dict], filename: str) -> int:
    """
    Embed and store document chunks in ChromaDB.

    Args:
        chunks: List of dicts with keys: page, chunk, chunk_index.
        filename: Original PDF filename (stored as metadata).

    Returns:
        Number of stored chunks.
    """
    if not chunks:
        return 0

    collection = _get_collection()

    texts = [c["chunk"] for c in chunks]
    embeddings = embed_texts(texts)

    ids = [f"{filename}-{c['chunk_index']}" for c in chunks]
    metadatas = [
        {
            "page": c["page"],
            "chunk_index": c["chunk_index"],
            "filename": filename,
        }
        for c in chunks
    ]

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return len(chunks)


# ---------------------------------------------------------------------------
# Retrieval
# ---------------------------------------------------------------------------
def search_similar_chunks(query: str, top_k: int | None = None) -> List[Dict]:
    """
    Retrieve the most relevant chunks for a given query.

    Returns:
        List of dicts: [{"page": int, "content": str, "score": float}, ...]
        sorted by relevance (best first).
    """
    collection = _get_collection()
    k = top_k or settings.top_k_results

    if collection.count() == 0:
        return []

    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )

    sources: List[Dict] = []

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for doc, meta, dist in zip(documents, metadatas, distances):
        # ChromaDB cosine distance: 0 = identical, 2 = opposite
        # Convert to a similarity score in [0, 1]
        score = max(0.0, 1.0 - dist / 2.0)

        sources.append(
            {
                "page": int(meta.get("page", 0)),
                "content": doc,
                "score": round(score, 4),
            }
        )

    return sources