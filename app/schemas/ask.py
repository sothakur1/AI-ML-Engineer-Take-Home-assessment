#Pydantic models for the /ask API contract.

from pydantic import BaseModel


class QuestionRequest(BaseModel):
    """Incoming question payload."""

    question: str


class AnswerResponse(BaseModel):
    """Outgoing answer payload."""

    answer: str
