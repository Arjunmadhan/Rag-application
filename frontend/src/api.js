async function request(path, options) {
  const response = await fetch(path, options)
  if (response.status === 204) return
  const data = await response.json().catch(() => null)
  if (!response.ok || !data) {
    throw new Error(typeof data?.detail === 'string' ? data.detail : 'Request failed. Try again.')
  }
  return data
}

export function uploadPdf(file) {
  const body = new FormData()
  body.append('pdf', file)
  return request('/api/documents', { method: 'POST', body })
}

export function askQuestion(documentId, question) {
  return request(`/api/documents/${documentId}/questions`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  })
}


export function removePdf(documentId) {
  return request('/api/documents/' + documentId, { method: 'DELETE' })
}
