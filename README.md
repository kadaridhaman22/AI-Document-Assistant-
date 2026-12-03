# AI Document Assistant

A retrieval-augmented generation (RAG) application for uploading a PDF and asking questions about its contents. Answers include source excerpts and page references so users can check where the information came from.

> **Attribution:** This repository is a fork of [abiraloui/ai-document-assistant](https://github.com/abiraloui/ai-document-assistant). The original implementation and its MIT licence remain credited to the upstream author.

## Features

- Upload and process PDF documents
- Extract text while preserving page numbers
- Split text into chunks and create sentence embeddings
- Store and retrieve chunks with ChromaDB
- Generate answers from retrieved context using a Groq-compatible LLM API
- Display source pages and excerpts with each answer

## Tech stack

- **Backend:** Python, FastAPI, Pydantic
- **Frontend:** React, Vite, JavaScript
- **Retrieval:** Sentence Transformers and ChromaDB
- **PDF processing:** PyMuPDF
- **LLM API:** Groq / OpenAI-compatible client

## Run locally

Requirements: Python 3.10+ and Node.js 18+.

### Backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add an LLM API key. Then start the API:

```bash
python -m uvicorn app.main:app --reload --port 8000
```

API docs: `http://localhost:8000/docs`.

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal (usually `http://localhost:5173`).

## API routes

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Health check |
| POST | `/documents/upload` | Upload and process a PDF |
| POST | `/chat` | Ask a question about the uploaded document |

The app is intended for text-based PDFs. Scanned documents may need OCR before their contents can be searched.
