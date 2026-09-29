"""
Centralized application configuration.

All values are loaded from the .env file using pydantic-settings.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # --- LLM ---
    llm_api_key: str = ""
    llm_model: str = "llama-3.3-70b-versatile"
    llm_base_url: str = "https://api.groq.com/openai/v1"

    # --- Embeddings ---
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"

    # --- ChromaDB ---
    chroma_db_path: str = "./chroma_db"
    chroma_collection_name: str = "documents"

    # --- RAG ---
    chunk_size: int = 800
    chunk_overlap: int = 100
    top_k_results: int = 4

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


# Singleton imported everywhere in the app
settings = Settings()