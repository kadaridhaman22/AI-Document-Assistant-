import { useState } from 'react'
import { askQuestion } from '../api'

export default function ChatBox({ disabled, onAnswer }) {
  const [question, setQuestion] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()

    const trimmed = question.trim()
    if (!trimmed || disabled || loading) return

    setLoading(true)
    setError('')

    try {
      const data = await askQuestion(trimmed)
      onAnswer(data)
    } catch (err) {
      setError(err.message || 'Something went wrong. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card">
      <h2 className="card__title">Ask a question</h2>
      <p className="card__subtitle">
        {disabled
          ? 'Upload a document first to enable the chat.'
          : 'Ask anything about the content of your PDF.'}
      </p>

      <form className="chat-form" onSubmit={handleSubmit}>
        <input
          type="text"
          className="chat-input"
          placeholder={
            disabled
              ? 'Waiting for a document...'
              : 'e.g. What is the main topic of this document?'
          }
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          disabled={disabled || loading}
          maxLength={2000}
        />

        <button
          type="submit"
          className="btn btn--primary"
          disabled={disabled || loading || !question.trim()}
        >
          {loading ? (
            <>
              <div className="spinner" />
              Thinking...
            </>
          ) : (
            <>
              <svg
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <line x1="22" y1="2" x2="11" y2="13" />
                <polygon points="22 2 15 22 11 13 2 9 22 2" />
              </svg>
              Ask AI
            </>
          )}
        </button>
      </form>

      {error && (
        <div className="status status--error" style={{ marginTop: 16 }}>
          <svg
            className="status__icon"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2.5"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <circle cx="12" cy="12" r="10" />
            <line x1="12" y1="8" x2="12" y2="12" />
            <line x1="12" y1="16" x2="12.01" y2="16" />
          </svg>
          <span>{error}</span>
        </div>
      )}
    </div>
  )
}