from pathlib import PureWindowsPath
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, UploadFile
from sqlalchemy import delete
from sqlalchemy.orm import Session

from ..database import get_session
from ..models import Document, Passage
from ..schemas import UploadedDocument
from ..services.pdf_reader import read_pdf
from ..services.retrieval import embed

router = APIRouter(prefix="/api/documents")
MAX_UPLOAD_BYTES = 20 * 1024 * 1024


@router.post("", response_model=UploadedDocument, status_code=201)
def upload_document(pdf: UploadFile, session: Annotated[Session, Depends(get_session)]):
    filename = PureWindowsPath(pdf.filename or "").name
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(415, "Choose a PDF file.")

    data = pdf.file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Choose a PDF smaller than 20 MB.")
    try:
        page_count, passages = read_pdf(data)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error

    vectors = embed([text for _, text in passages]).tolist()
    document = Document(filename=filename, page_count=page_count)
    session.add(document)
    session.flush()
    session.add_all(
        Passage(document_id=document.id, page=page, text=text, embedding=vector)
        for (page, text), vector in zip(passages, vectors, strict=True)
    )
    result = UploadedDocument(id=document.id, filename=filename, page_count=page_count)
    session.commit()
    return result


@router.delete("/{document_id}", status_code=204)
def remove_document(document_id: UUID, session: Annotated[Session, Depends(get_session)]):
    session.execute(delete(Document).where(Document.id == document_id))
    session.commit()
    return Response(status_code=204)
