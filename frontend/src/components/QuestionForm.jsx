import React, { useState } from 'react'

export default function QuestionForm({ disabled, onAsk }) {
  const [question, setQuestion] = useState('')

  return (
    <form className="panel" onSubmit={(event) => {
      event.preventDefault()
      if (question.trim()) onAsk(question.trim())
    }}>
      <label htmlFor="question">Your question</label>
      <textarea id="question" value={question} onChange={(event) => setQuestion(event.target.value)}
        placeholder="What would you like to know?" rows={3} maxLength={1000} disabled={disabled} required />
      <button disabled={disabled || !question.trim()}>Ask question</button>
    </form>
  )
}
