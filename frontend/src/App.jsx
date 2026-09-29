import { useState } from 'react'
import FileUpload from './components/FileUpload'
import ChatBox from './components/ChatBox'
import Answer from './components/Answer'
import Sources from './components/Sources'

export default function App() {
  const [documentInfo, setDocumentInfo] = useState(null)
  const [answer, setAnswer] = useState('')
  const [sources, setSources] = useState([])

  const isDocumentReady = documentInfo !== null

  const handleDocumentReady = (info) => {
    setDocumentInfo(info)
    setAnswer('')
    setSources([])
  }

  const handleAnswer = (data) => {
    setAnswer(data.answer)
    setSources(data.sources || [])
  }

  return (
    <div className="app">
      {/* ---------------- Header ---------------- */}
      <header className="header">
        <div className="container header__inner">
          <div className="header__logo">
            <svg
              viewBox="0 0 24 24"
              fill="none"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
              <polyline points="14 2 14 8 20 8" />
              <line x1="9" y1="13" x2="15" y2="13" />
              <line x1="9" y1="17" x2="15" y2="17" />
            </svg>
          </div>
          <div className="header__text">
            <h1>AI Document Assistant</h1>
            <p>Ask questions about your documents using AI</p>
          </div>
        </div>
      </header>

      {/* ---------------- Main ---------------- */}
      <main className="main">
        <div className="container" style={{ display: 'flex', flexDirection: 'column', gap: '28px' }}>
          <FileUpload onDocumentReady={handleDocumentReady} />
          <ChatBox
            disabled={!isDocumentReady}
            onAnswer={handleAnswer}
          />
          {answer && (
            <div className="card">
              <Answer text={answer} />
              <Sources items={sources} />
            </div>
          )}
        </div>
      </main>

      {/* ---------------- Footer ---------------- */}
      <footer className="footer">
        AI Document Assistant · RAG Pipeline · Built with FastAPI + React
      </footer>
    </div>
  )
}