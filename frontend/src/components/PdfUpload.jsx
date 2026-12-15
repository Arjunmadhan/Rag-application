import React from 'react'

export default function PdfUpload({ document, busy, onUpload, onRemove }) {
  return (
    <section className="panel">
      <form onSubmit={(event) => {
        event.preventDefault()
        const form = event.currentTarget
        const file = new FormData(form).get('pdf')
        if (file?.size) onUpload(file).then((uploaded) => { if (uploaded) form.reset() })
      }}>
        <label htmlFor="pdf">PDF document</label>
        <p className="hint">Choose a text-based PDF up to 20 MB.</p>
        <div className="form-row">
          <input id="pdf" name="pdf" type="file" accept=".pdf,application/pdf" required disabled={busy} />
          <button disabled={busy}>Upload PDF</button>
        </div>
      </form>
      {document && (
        <div className="active-document">
          <p className="document">{document.filename} · {document.page_count} pages</p>
          <button type="button" className="secondary" disabled={busy} onClick={onRemove}>Remove PDF</button>
        </div>
      )}
    </section>
  )
}
