import React, { useState } from 'react'
import { askQuestion, removePdf, uploadPdf } from './api.js'
import AnswerPanel from './components/AnswerPanel.jsx'
import PdfUpload from './components/PdfUpload.jsx'
import QuestionForm from './components/QuestionForm.jsx'

export default function App() {
  const [document, setDocument] = useState(null)
  const [result, setResult] = useState(null)
  const [status, setStatus] = useState('')
  const [error, setError] = useState('')

  async function upload(file) {
    setStatus('Indexing PDF…')
    setError('')
    try {
      setDocument(await uploadPdf(file))
      setResult(null)
      return true
    } catch (failure) {
      setError(failure.message)
      return false
    } finally {
      setStatus('')
    }
  }

  async function ask(question) {
    setStatus('Searching the PDF…')
    setResult(null)
    setError('')
    try {
      setResult(await askQuestion(document.id, question))
    } catch (failure) {
      setError(failure.message)
    } finally {
      setStatus('')
    }
  }

  async function remove() {
    setStatus('Removing PDF…')
    setError('')
    try {
      await removePdf(document.id)
      setDocument(null)
      setResult(null)
    } catch (failure) {
      setError(failure.message)
    } finally {
      setStatus('')
    }
  }

  return (
    <main>
      <header><h1>PDF Q&amp;A</h1></header>
      <PdfUpload document={document} busy={Boolean(status)} onUpload={upload} onRemove={remove} />
      <QuestionForm key={document?.id} disabled={!document || Boolean(status)} onAsk={ask} />
      {status && <p role="status">{status}</p>}
      {error && <p className="error" role="alert">{error}</p>}
      {result && <AnswerPanel result={result} />}
    </main>
  )
}
