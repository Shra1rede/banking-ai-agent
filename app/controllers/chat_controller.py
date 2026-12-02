import asyncio
import logging
from fastapi import APIRouter, Request, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat

router = APIRouter(prefix='/api/v1')
logger = logging.getLogger(__name__)

@router.post('/chat', response_model=ChatResponse)
async def ask(body: ChatRequest, request: Request):
    try:
        return await asyncio.wait_for(chat(request.app.state.graph, body.message), timeout=90)
    except TimeoutError:
        raise HTTPException(504, 'Agent request timed out') from None
    except Exception as exc:
        logger.error('Agent request failed: %s', type(exc).__name__)
        raise HTTPException(502, 'Agent could not complete the request') from None
