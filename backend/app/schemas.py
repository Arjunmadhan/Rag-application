from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class UploadedDocument(BaseModel):
    id: UUID
    filename: str
    page_count: int


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=1000)

    @field_validator("question", mode="before")
    @classmethod
    def strip_question(cls, value):
        return value.strip() if isinstance(value, str) else value


class Answer(BaseModel):
    answer: str
