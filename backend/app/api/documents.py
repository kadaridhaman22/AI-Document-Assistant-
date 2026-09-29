"""
Documents API.

Exposes the /documents/upload endpoint.
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, status

from app.config import settings
from app.schemas.chat import DocumentUploadResponse
from app.services import pdf_service, rag_service

router = APIRouter(prefix="/documents", tags=["documents"])


MAX_FILE_SIZE_MB = 20
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024


@router.post(
    "/upload",
    response_model=DocumentUploadResponse,
    status_code=status.HTTP_200_OK,
)
async def upload_document(file: UploadFile = File(...)) -> DocumentUploadResponse:
    """
    Upload a PDF, extract its text, chunk it, embed it, and store it in ChromaDB.
    """
    # --- 1. Validate filename / content type ---
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file was provided.")

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are accepted.",
        )

    if file.content_type not in ("application/pdf", "application/octet-stream"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a PDF.",
        )

    # --- 2. Read the file bytes ---
    file_bytes = await file.read()

    if len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    if len(file_bytes) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File is too large. Maximum size is {MAX_FILE_SIZE_MB} MB.",
        )

    # --- 3. Extract text from the PDF ---
    try:
        pages = pdf_service.extract_text_from_pdf(file_bytes)
    except pdf_service.PDFProcessingError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # --- 4. Chunk the extracted text ---
    chunks = pdf_service.chunk_pages(
        pages,
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )

    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="No text chunks could be created from this PDF.",
        )

    # --- 5. Reset the collection and store chunks ---
    try:
        rag_service.reset_collection()
        stored = rag_service.store_chunks(chunks, filename=file.filename)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to store document embeddings: {exc}",
        ) from exc

    # --- 6. Return the summary ---
    return DocumentUploadResponse(
        filename=file.filename,
        pages=len(pages),
        chunks=stored,
        status="Document processed successfully. You can now ask questions.",
    )