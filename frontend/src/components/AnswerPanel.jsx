import React from 'react'

export default function AnswerPanel({ result }) {
  return (
    <section className="panel" aria-labelledby="answer-title">
      <h2 id="answer-title">Answer</h2>
      <p className="answer">{result.answer}</p>
    </section>
  )
}
