"""
PDF processing service.

Responsibilities:
- Validate that an uploaded file is a PDF.
- Extract text page by page using PyMuPDF.
- Split the extracted text into overlapping chunks.
"""

from typing import List, Dict
import io

import fitz  # PyMuPDF


class PDFProcessingError(Exception):
    """Raised when a PDF cannot be processed."""


# ---------------------------------------------------------------------------
# Text extraction
# ---------------------------------------------------------------------------
def extract_text_from_pdf(file_bytes: bytes) -> List[Dict]:
    """
    Extract text from a PDF file, preserving page numbers.

    Args:
        file_bytes: Raw bytes of the uploaded PDF.

    Returns:
        A list of dicts: [{"page": 1, "text": "..."}, ...]

    Raises:
        PDFProcessingError: if the file is not a valid PDF or contains no text.
    """
    try:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
    except Exception as exc:
        raise PDFProcessingError(f"Invalid or corrupted PDF file: {exc}") from exc

    pages: List[Dict] = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if text:
            pages.append({"page": page_number, "text": text})

    doc.close()

    if not pages:
        raise PDFProcessingError(
            "The uploaded PDF contains no extractable text. "
            "It may be a scanned document (image-only) without OCR."
        )

    return pages


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------
def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> List[str]:
    """
    Split a long text into overlapping chunks of roughly `chunk_size` characters.

    The split prefers sentence boundaries when possible to keep chunks meaningful.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be between 0 and chunk_size - 1")

    text = text.replace("\n", " ").strip()
    if not text:
        return []

    chunks: List[str] = []
    start = 0
    length = len(text)

    while start < length:
        end = min(start + chunk_size, length)

        # Try to cut at the last sentence-ending punctuation inside the window.
        if end < length:
            window = text[start:end]
            for sep in (". ", "! ", "? ", "\n"):
                pos = window.rfind(sep)
                if pos != -1 and pos > chunk_size // 2:
                    end = start + pos + len(sep)
                    break

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= length:
            break

        start = end - chunk_overlap

    return chunks


def chunk_pages(
    pages: List[Dict],
    chunk_size: int = 800,
    chunk_overlap: int = 100,
) -> List[Dict]:
    """
    Apply chunking to each page, keeping the page number attached to each chunk.

    Returns:
        A list of dicts: [{"page": 1, "chunk": "...", "chunk_index": 0}, ...]
    """
    all_chunks: List[Dict] = []
    global_index = 0

    for page in pages:
        page_chunks = chunk_text(
            page["text"], chunk_size=chunk_size, chunk_overlap=chunk_overlap
        )
        for chunk in page_chunks:
            all_chunks.append(
                {
                    "page": page["page"],
                    "chunk": chunk,
                    "chunk_index": global_index,
                }
            )
            global_index += 1

    return all_chunks