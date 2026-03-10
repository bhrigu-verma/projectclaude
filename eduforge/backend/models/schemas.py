from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Document(BaseModel):
    id: str
    filename: str
    file_path: str
    knowledge_base_id: Optional[str] = None
    uploaded_at: str
    status: str = "pending"
    chunks: int = 0
    page_count: int = 1

class DocumentList(BaseModel):
    documents: List[Document]
    total: int

class ChatRequest(BaseModel):
    message: str
    knowledge_base_id: Optional[str] = None
    mode: str = "helpful"
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    sources: List[dict] = []
    session_id: Optional[str] = None

class KnowledgeBase(BaseModel):
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    created_at: Optional[str] = None
    document_count: int = 0

class KnowledgeBaseCreate(BaseModel):
    name: str
    description: Optional[str] = None

class Source(BaseModel):
    document_id: str
    filename: str
    chunk_id: str
    content: str
    score: float

class QueryResult(BaseModel):
    response: str
    sources: List[Source]
    mode: str
