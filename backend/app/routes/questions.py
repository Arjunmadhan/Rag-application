from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_session
from ..models import Document, Passage
from ..schemas import Answer, Question
from ..services.llm import AnswerServiceUnavailable, generate_answer
from ..services.retrieval import search

router = APIRouter(prefix="/api/documents")
NO_ANSWER = "I couldn’t find an answer in this PDF."


@router.post("/{document_id}/questions", response_model=Answer)
def ask_question(
    document_id: UUID, body: Question, session: Annotated[Session, Depends(get_session)]
):
    if session.get(Document, document_id) is None:
        raise HTTPException(404, "This PDF could not be found. Upload it again.")
    passages = session.scalars(
        select(Passage).where(Passage.document_id == document_id).order_by(Passage.id)
    ).all()
    session.expunge_all()
    session.rollback()

    matches = search(body.question, passages)
    if not matches:
        return Answer(answer=NO_ANSWER)
    try:
        generated = generate_answer(body.question, matches)
    except AnswerServiceUnavailable as error:
        raise HTTPException(503, "The answer service is temporarily unavailable. Try asking again in a moment.") from error
    return Answer(answer=generated.answer if generated.sources else NO_ANSWER)
