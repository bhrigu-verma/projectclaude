from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

router = APIRouter()

# In-memory knowledge base storage
knowledge_bases = {}

class KnowledgeBase(BaseModel):
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    created_at: Optional[str] = None
    document_count: int = 0

class KnowledgeBaseCreate(BaseModel):
    name: str
    description: Optional[str] = None

@router.post("/", response_model=KnowledgeBase)
async def create_knowledge_base(kb: KnowledgeBaseCreate):
    """Create a new knowledge base"""
    kb_id = str(uuid.uuid4())
    knowledge_bases[kb_id] = {
        "id": kb_id,
        "name": kb.name,
        "description": kb.description,
        "created_at": datetime.utcnow().isoformat(),
        "document_count": 0
    }
    return knowledge_bases[kb_id]

@router.get("/", response_model=List[KnowledgeBase])
async def list_knowledge_bases():
    """List all knowledge bases"""
    return list(knowledge_bases.values())

@router.get("/{kb_id}", response_model=KnowledgeBase)
async def get_knowledge_base(kb_id: str):
    """Get a specific knowledge base"""
    if kb_id not in knowledge_bases:
        raise HTTPException(status_code=404, detail="Knowledge base not found")
    return knowledge_bases[kb_id]

@router.delete("/{kb_id}")
async def delete_knowledge_base(kb_id: str):
    """Delete a knowledge base and all its documents"""
    if kb_id not in knowledge_bases:
        raise HTTPException(status_code=404, detail="Knowledge base not found")

    # Delete knowledge base
    del knowledge_bases[kb_id]

    # TODO: Delete all associated documents and vectors

    return {"message": "Knowledge base deleted"}

@router.put("/{kb_id}", response_model=KnowledgeBase)
async def update_knowledge_base(kb_id: str, kb: KnowledgeBaseCreate):
    """Update a knowledge base"""
    if kb_id not in knowledge_bases:
        raise HTTPException(status_code=404, detail="Knowledge base not found")

    knowledge_bases[kb_id]["name"] = kb.name
    knowledge_bases[kb_id]["description"] = kb.description

    return knowledge_bases[kb_id]
