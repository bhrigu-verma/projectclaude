from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

from services.rag import query_knowledge_base
from models.schemas import ChatRequest, ChatResponse

router = APIRouter()

# In-memory chat history
chat_history = {}

class ChatRequest(BaseModel):
    message: str
    knowledge_base_id: Optional[str] = None
    mode: str = "helpful"  # helpful, socratic
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    sources: List[dict] = []
    session_id: Optional[str] = None

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with the knowledge base"""
    if not request.message:
        raise HTTPException(status_code=400, detail="Message is required")

    try:
        result = await query_knowledge_base(
            query=request.message,
            knowledge_base_id=request.knowledge_base_id,
            mode=request.mode
        )
        return ChatResponse(
            response=result["response"],
            sources=result.get("sources", []),
            session_id=request.session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{session_id}")
async def get_chat_history(session_id: str):
    """Get chat history for a session"""
    return chat_history.get(session_id, [])

@router.delete("/history/{session_id}")
async def clear_chat_history(session_id: str):
    """Clear chat history for a session"""
    if session_id in chat_history:
        del chat_history[session_id]
    return {"message": "Chat history cleared"}
