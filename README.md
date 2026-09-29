<div align="center">



\# 🤖 AI Document Assistant



\*\*Ask questions about your documents using AI\*\*



An end-to-end RAG (Retrieval-Augmented Generation) application that lets you upload a PDF and chat with its content — with \*\*source/page citations\*\* for every answer.



\[!\[Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python\&logoColor=white)](https://www.python.org/)

\[!\[FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi\&logoColor=white)](https://fastapi.tiangolo.com/)

\[!\[React](https://img.shields.io/badge/React-18-61DAFB?logo=react\&logoColor=white)](https://react.dev/)

\[!\[ChromaDB](https://img.shields.io/badge/ChromaDB-1.0-FF6B6B)](https://www.trychroma.com/)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)



</div>



\---

## 📸 Screenshots

### 1. Upload your PDF

![Upload interface](docs/screenshot-1.png)

### 2. Document ready — start asking questions

![Document loaded](docs/screenshot-2.png)

### 3. Grounded answer with source citations

![Answer and sources](docs/screenshot-3.png)

\## 📖 Overview



\*\*AI Document Assistant\*\* is a full-stack AI application built as a Master's-level portfolio project.

Upload a PDF, ask questions in natural language (English, French, Arabic, ...), and get \*\*grounded answers\*\* generated strictly from the document content — never invented.



Every answer comes with the \*\*exact pages and text chunks\*\* used by the retrieval system.



\---



\## ✨ Features



\- 📄 \*\*PDF Upload\*\* — drag \& drop interface with validation (type, size, empty files)

\- 🔍 \*\*Semantic Search\*\* — sentence embeddings + cosine similarity via ChromaDB

\- 🧠 \*\*RAG Pipeline\*\* — real retrieval-augmented generation, not just a chatbot

\- 💬 \*\*Grounded Q\&A\*\* — LLM answers only from retrieved context

\- 📌 \*\*Source Citations\*\* — every answer shows the pages and excerpts used

\- 🌍 \*\*Multilingual\*\* — ask in French, English, Arabic, ...; answers follow your language

\- ⚡ \*\*Modern UI\*\* — clean, responsive, single-page React interface

\- 🛡️ \*\*No Hallucinations\*\* — if the answer isn't in the document, the system says so



\---



\## 🏗️ Architecture



```

&#x20;  ┌───────────────────┐

&#x20;  │   React Frontend  │   (Vite + JavaScript + CSS)

&#x20;  └─────────┬─────────┘

&#x20;            │  HTTP (fetch)

&#x20;            ▼

&#x20;  ┌───────────────────┐

&#x20;  │  FastAPI Backend  │   (Python 3.13)

&#x20;  └─────────┬─────────┘

&#x20;            │

&#x20;            ├─► PyMuPDF              ──► text extraction (per page)

&#x20;            ├─► SentenceTransformers ──► embeddings

&#x20;            ├─► ChromaDB             ──► vector storage + search

&#x20;            └─► Groq LLM             ──► grounded answer generation

```



\### RAG Pipeline



```

PDF  →  Text extraction  →  Chunking  →  Embeddings

&#x20;    →  ChromaDB  →  Semantic search  →  Context

&#x20;    →  LLM  →  Answer + Sources

```



\---



\## 🛠️ Technologies



| Layer | Technology |

|-------|-----------|

| \*\*Frontend\*\* | React 18, JavaScript, Vite, CSS |

| \*\*Backend\*\* | FastAPI, Python 3.13, Uvicorn |

| \*\*AI / LLM\*\* | Groq API (`openai/gpt-oss-120b`) |

| \*\*Embeddings\*\* | Sentence Transformers (`all-MiniLM-L6-v2`) |

| \*\*Vector DB\*\* | ChromaDB |

| \*\*PDF Parsing\*\* | PyMuPDF |

| \*\*Validation\*\* | Pydantic v2 |



\---



\## 🚀 Installation



\### Prerequisites



\- Python 3.10+

\- Node.js 18+

\- A free \*\*Groq API key\*\* → \[console.groq.com/keys](https://console.groq.com/keys)



\### 1️⃣ Backend (FastAPI)



```bash

cd backend

python -m venv venv



\# Windows

venv\\Scripts\\activate

\# macOS / Linux

source venv/bin/activate



pip install -r requirements.txt



\# Create the .env file

copy .env.example .env      # Windows

cp .env.example .env        # macOS / Linux

```



Edit `.env` and add your Groq key:



```env

LLM\_API\_KEY=gsk\_your\_key\_here

LLM\_MODEL=openai/gpt-oss-120b

LLM\_BASE\_URL=https://api.groq.com/openai/v1

```



Start the backend:



```bash

python -m uvicorn app.main:app --reload --port 8000

```



API available at → http://127.0.0.1:8000/docs



\### 2️⃣ Frontend (React + Vite)



In a \*\*second terminal\*\*:



```bash

cd frontend

npm install

npm run dev

```



Open → http://localhost:5173



\---



\## 🎯 Usage



1\. \*\*Start both servers\*\* (FastAPI on `:8000`, Vite on `:5173`)

2\. Open http://localhost:5173

3\. \*\*Drag \& drop a PDF\*\* (with extractable text — not a scan)

4\. Wait for the status: \*\*"Document ready. Ask a question."\*\*

5\. Type your question and click \*\*Ask AI\*\*

6\. Read the answer and check the \*\*sources\*\* below (pages + excerpts)



\### 💡 Example



\*\*Question:\*\* `"What are the main challenges of AI mentioned in this document?"`



\*\*Answer:\*\*



> The document identifies four main challenges:

> - \*\*Data privacy\*\* — the collection of vast amounts of data raises ethical and regulatory issues

> - \*\*Algorithmic bias\*\* — AI can perpetuate existing societal biases from training data

> - \*\*Job displacement\*\* — automation may cause major shifts in the job market

> - \*\*System complexity\*\* — AI/ML systems are hard to understand and maintain



\*\*Sources:\*\*



| Page | Relevance | Excerpt |

|------|-----------|---------|

| 8 | 54% | \*"The collection and use of vast amounts of data raise significant ethical and privacy issues..."\* |

| 3 | 52% | \*"AI refers to the simulation of human intelligence processes by machines..."\* |

| 10 | 52% | \*"AI and Machine Learning are powerful, interconnected forces redefining industries..."\* |



\---



\## 📁 Project Structure



```

ai-document-assistant/

│

├── backend/                    # FastAPI application

│   ├── app/

│   │   ├── api/

│   │   │   ├── documents.py    # POST /documents/upload

│   │   │   └── chat.py         # POST /chat

│   │   ├── services/

│   │   │   ├── pdf\_service.py       # PyMuPDF extraction + chunking

│   │   │   ├── embedding\_service.py # Sentence Transformers

│   │   │   ├── rag\_service.py       # ChromaDB storage + search

│   │   │   └── llm\_service.py       # Groq / OpenAI-compatible client

│   │   ├── schemas/

│   │   │   └── chat.py         # Pydantic models

│   │   ├── config.py           # Env-based settings

│   │   └── main.py             # App entry point

│   ├── requirements.txt

│   └── .env.example

│

├── frontend/                   # React + Vite SPA

│   ├── src/

│   │   ├── components/

│   │   │   ├── FileUpload.jsx

│   │   │   ├── ChatBox.jsx

│   │   │   ├── Answer.jsx

│   │   │   └── Sources.jsx

│   │   ├── App.jsx

│   │   ├── api.js

│   │   ├── main.jsx

│   │   └── index.css

│   ├── package.json

│   └── vite.config.js

│

└── README.md

```



\---



\## 🔒 API Endpoints



| Method | Endpoint | Description |

|--------|----------|-------------|

| `GET` | `/` | Health check |

| `POST` | `/documents/upload` | Upload + process a PDF |

| `POST` | `/chat` | Ask a question (RAG pipeline) |



\### Example: `/chat`



\*\*Request\*\*



```json

{ "question": "What is machine learning?" }

```



\*\*Response\*\*



```json

{

&#x20; "answer": "Machine Learning is a subset of AI that focuses on systems learning from data...",

&#x20; "sources": \[

&#x20;   {

&#x20;     "page": 3,

&#x20;     "content": "Machine Learning is a crucial subset of AI...",

&#x20;     "score": 0.82

&#x20;   }

&#x20; ]

}

```



\---



\## 🧠 Design Decisions



\- \*\*Singleton embedding model\*\* — loaded once per process to avoid reloading on every request

\- \*\*Per-page chunking\*\* — preserves page numbers for accurate citations

\- \*\*ChromaDB reset on upload\*\* — ensures queries only target the current document

\- \*\*Strict system prompt\*\* — prevents the LLM from inventing information

\- \*\*Environment-based LLM config\*\* — swap Groq / OpenAI / OpenRouter by changing 3 env vars



\---



\## 👩‍💻 Author



\*\*Abir Aloui\*\*



\- 🎓 Master's Student

\- 📧 alouiabir470@gmail.com

\- 🐙 GitHub: \[@abiraloui](https://github.com/abiraloui)



\---



\## 📄 License



This project is licensed under the \*\*MIT License\*\* — see the \[LICENSE](LICENSE) file for details.



\---



<div align="center">



\*\*⭐ If you find this project useful, give it a star!\*\*



</div>

