from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os

from api import documents, chat, knowledge

app = FastAPI(title="EduForge API", description="Self-hosted AI Teaching Assistant Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(knowledge.router, prefix="/api/knowledge", tags=["knowledge"])

@app.get("/")
async def root():
    return {"message": "EduForge API - Self-hosted AI Teaching Assistant"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

class ChatRequest(BaseModel):
    message: str
    knowledge_base_id: Optional[str] = None
    mode: str = "helpful"  # helpful, socratic

class ChatResponse(BaseModel):
    response: str
    sources: List[dict] = []
