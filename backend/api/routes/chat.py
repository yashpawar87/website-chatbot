import logging
from fastapi import APIRouter, HTTPException
from fastapi.concurrency import run_in_threadpool
from backend.api.schemas.request import ChatRequest
from backend.api.schemas.response import ChatResponse
from backend.api.services.chat_service import ChatService

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Running synchronous LangChain code in a threadpool to avoid blocking the event loop
        response = await run_in_threadpool(ChatService.get_answer, request.question)
        return response
    except Exception as e:
        logger.error(f"Error processing chat request: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error")
