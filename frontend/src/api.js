/**
 * API client for the AI Document Assistant backend.
 *
 * All requests go through the Vite proxy (/api -> http://127.0.0.1:8000).
 */

const API_BASE = '/api'

/**
 * Upload a PDF file to the backend.
 *
 * @param {File} file - The PDF file to upload.
 * @returns {Promise<{filename: string, pages: number, chunks: number, status: string}>}
 */
export async function uploadDocument(file) {
  const formData = new FormData()
  formData.append('file', file)

  const response = await fetch(`${API_BASE}/documents/upload`, {
    method: 'POST',
    body: formData,
  })

  if (!response.ok) {
    const error = await response.json().catch(() => ({}))
    throw new Error(error.detail || `Upload failed (${response.status})`)
  }

  return response.json()
}

/**
 * Ask a question about the uploaded document.
 *
 * @param {string} question - The user's question.
 * @returns {Promise<{answer: string, sources: Array<{page: number, content: string, score: number}>}>}
 */
export async function askQuestion(question) {
  const response = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  })

  if (!response.ok) {
    const error = await response.json().catch(() => ({}))
    throw new Error(error.detail || `Request failed (${response.status})`)
  }

  return response.json()
}