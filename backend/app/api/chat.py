"""
Chat API.

Exposes the /chat endpoint, which runs the full RAG pipeline:
    question -> embedding -> ChromaDB search -> context -> LLM -> answer
"""

from fastapi import APIRouter, HTTPException, status

from app.schemas.chat import ChatRequest, ChatResponse, SourceItem
from app.services import rag_service, llm_service

router = APIRouter(tags=["chat"])


@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Answer a question using the RAG pipeline.
    """
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="The question cannot be empty.")

    # --- 1. Retrieve the most relevant chunks ---
    try:
        sources = rag_service.search_similar_chunks(question)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to search the document: {exc}",
        ) from exc

    if not sources:
        # No document has been uploaded yet (or the DB is empty).
        return ChatResponse(
            answer=(
                "I couldn't find this information in the uploaded document. "
                "Please upload a PDF first."
            ),
            sources=[],
        )

    # --- 2. Generate a grounded answer with the LLM ---
    try:
        answer = llm_service.generate_answer(question, sources)
    except RuntimeError as exc:
        # Configuration error (e.g. missing API key)
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"The LLM provider returned an error: {exc}",
        ) from exc

    # --- 3. Build the response ---
    source_items = [
        SourceItem(page=s["page"], content=s["content"], score=s["score"])
        for s in sources
    ]

    return ChatResponse(answer=answer, sources=source_items)