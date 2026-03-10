from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import os
import uuid
from datetime import datetime

from services.document_processor import process_document
from models.schemas import Document, DocumentList

router = APIRouter()

UPLOAD_DIR = "./data/documents"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# In-memory storage (replace with DB in production)
documents_db = {}

@router.post("/upload", response_model=Document)
async def upload_document(file: UploadFile = File(...), knowledge_base_id: str = None):
    """Upload and process a document"""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    # Validate file type
    allowed_extensions = {'.pdf', '.txt', '.md', '.docx', '.pptx'}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"File type not supported. Allowed: {allowed_extensions}"
        )

    # Generate unique ID
    doc_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{doc_id}_{file.filename}")

    # Save file
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    # Process document
    try:
        result = await process_document(file_path, file.filename, doc_id, knowledge_base_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")

    # Store metadata
    documents_db[doc_id] = {
        "id": doc_id,
        "filename": file.filename,
        "file_path": file_path,
        "knowledge_base_id": knowledge_base_id,
        "uploaded_at": datetime.utcnow().isoformat(),
        "status": "processed",
        "chunks": result.get("chunks", 0),
        "page_count": result.get("page_count", 1)
    }

    return documents_db[doc_id]

@router.get("/", response_model=List[Document])
async def list_documents(knowledge_base_id: str = None):
    """List all documents"""
    docs = list(documents_db.values())
    if knowledge_base_id:
        docs = [d for d in docs if d.get("knowledge_base_id") == knowledge_base_id]
    return docs

@router.get("/{doc_id}", response_model=Document)
async def get_document(doc_id: str):
    """Get a specific document"""
    if doc_id not in documents_db:
        raise HTTPException(status_code=404, detail="Document not found")
    return documents_db[doc_id]

@router.delete("/{doc_id}")
async def delete_document(doc_id: str):
    """Delete a document"""
    if doc_id not in documents_db:
        raise HTTPException(status_code=404, detail="Document not found")

    # Delete file
    doc = documents_db[doc_id]
    if os.path.exists(doc["file_path"]):
        os.remove(doc["file_path"])

    # Delete from vector store
    # TODO: Implement vector deletion

    del documents_db[doc_id]
    return {"message": "Document deleted"}
