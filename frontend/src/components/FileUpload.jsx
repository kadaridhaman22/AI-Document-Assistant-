import { useRef, useState } from 'react'
import { uploadDocument } from '../api'

const MAX_SIZE_MB = 20

export default function FileUpload({ onDocumentReady }) {
  const inputRef = useRef(null)
  const [dragging, setDragging] = useState(false)
  const [status, setStatus] = useState({ type: 'idle', message: '' })
  const [documentInfo, setDocumentInfo] = useState(null)
  const [uploading, setUploading] = useState(false)

  const openFilePicker = () => {
    if (!uploading) inputRef.current?.click()
  }

  const validateFile = (file) => {
    if (!file) return 'No file selected.'
    if (!file.name.toLowerCase().endsWith('.pdf')) {
      return 'Only PDF files are accepted.'
    }
    if (file.size > MAX_SIZE_MB * 1024 * 1024) {
      return `File is too large. Maximum size is ${MAX_SIZE_MB} MB.`
    }
    if (file.size === 0) {
      return 'The selected file is empty.'
    }
    return null
  }

  const handleFile = async (file) => {
    const error = validateFile(file)
    if (error) {
      setStatus({ type: 'error', message: error })
      return
    }

    setUploading(true)
    setDocumentInfo(null)
    setStatus({ type: 'loading', message: 'Analyzing your document...' })

    try {
      const data = await uploadDocument(file)
      setDocumentInfo(data)
      setStatus({
        type: 'success',
        message: 'Document ready. Ask a question.',
      })
      onDocumentReady(data)
    } catch (err) {
      setStatus({ type: 'error', message: err.message })
    } finally {
      setUploading(false)
    }
  }

  // ----- Drag & Drop handlers -----
  const handleDragOver = (e) => {
    e.preventDefault()
    if (!uploading) setDragging(true)
  }

  const handleDragLeave = (e) => {
    e.preventDefault()
    setDragging(false)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    if (uploading) return

    const file = e.dataTransfer.files?.[0]
    if (file) handleFile(file)
  }

  const handleInputChange = (e) => {
    const file = e.target.files?.[0]
    if (file) handleFile(file)
    e.target.value = '' // allow re-upload of the same file
  }

  // ----- Style helper -----
  const uploadClass = [
    'upload',
    dragging ? 'upload--dragging' : '',
    uploading ? 'upload--disabled' : '',
  ]
    .filter(Boolean)
    .join(' ')

  const statusClass = `status status--${
    status.type === 'loading' ? 'info' : status.type
  }`

  return (
    <div className="card">
      <h2 className="card__title">Upload a document</h2>
      <p className="card__subtitle">
        Drag & drop a PDF file here, or click to browse. Maximum size: {MAX_SIZE_MB} MB.
      </p>

      <div
        className={uploadClass}
        onClick={openFilePicker}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        role="button"
        tabIndex={0}
      >
        <input
          ref={inputRef}
          type="file"
          accept="application/pdf,.pdf"
          className="upload__input"
          onChange={handleInputChange}
          disabled={uploading}
        />

        <div className="upload__icon">
          <svg
            viewBox="0 0 24 24"
            fill="none"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
            <polyline points="17 8 12 3 7 8" />
            <line x1="12" y1="3" x2="12" y2="15" />
          </svg>
        </div>

        <div className="upload__title">
          {uploading ? 'Processing...' : 'Drop your PDF here'}
        </div>
        <div className="upload__hint">or click to select a file</div>
      </div>

      {/* File info */}
      {documentInfo && (
        <div className="file-info">
          <div className="file-info__icon">
            <svg
              viewBox="0 0 24 24"
              fill="none"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
              <polyline points="14 2 14 8 20 8" />
            </svg>
          </div>
          <div className="file-info__details">
            <div className="file-info__name">{documentInfo.filename}</div>
            <div className="file-info__meta">
              {documentInfo.pages} page{documentInfo.pages > 1 ? 's' : ''} ·{' '}
              {documentInfo.chunks} chunk{documentInfo.chunks > 1 ? 's' : ''}
            </div>
          </div>
        </div>
      )}

      {/* Status */}
      {status.type !== 'idle' && (
        <div className={statusClass}>
          {status.type === 'loading' ? (
            <div className="spinner" />
          ) : status.type === 'success' ? (
            <svg
              className="status__icon"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2.5"
              strokeLinecap="round"
              strokeLinejoin="round"
            >
              <polyline points="20 6 9 17 4 12" />
            </svg>
          ) : (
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
          )}
          <span>{status.message}</span>
        </div>
      )}
    </div>
  )
}