"""HTTP endpoints for question answering.

Only request/response wiring lives here; business logic is delegated to the
service layer.
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.ask import QuestionRequest, AnswerResponse
from app.services.qa_service import QAService
import logging
logger = logging.getLogger(__name__)
router = APIRouter()


def get_qa_service() -> QAService:
    """Dependency injection hook for QAService.

    In tests you can override this dependency with a fake implementation.
    """
    return QAService()


@router.post("/ask", response_model=AnswerResponse)
async def ask_question(
    payload: QuestionRequest,
    service: QAService = Depends(get_qa_service),
) -> AnswerResponse:
    #Accept a NL question and return an answer.    
    try:
        return await service.answer(payload)
    except Exception as exc:
        logger.exception("Error while answering question")
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to answer question: {exc}",
        ) 

