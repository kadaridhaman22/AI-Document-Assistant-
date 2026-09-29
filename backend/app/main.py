"""
AI Document Assistant - FastAPI application entry point.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import documents, chat


app = FastAPI(
    title="AI Document Assistant",
    description=(
        "Upload a PDF and ask questions about its content using a RAG pipeline."
    ),
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# CORS (allow the React dev server to call the API)
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
app.include_router(documents.router)
app.include_router(chat.router)


@app.get("/", tags=["health"])
async def root() -> dict:
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "AI Document Assistant API",
        "version": "1.0.0",
    }


@app.get("/health", tags=["health"])
async def health() -> dict:
    """Simple health endpoint."""
    return {"status": "healthy"}