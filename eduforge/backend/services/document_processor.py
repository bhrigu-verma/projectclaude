"""
Document processor service - extracts text from various file formats
"""
import os
import asyncio
from typing import Dict, Any

import PyPDF2
import docx
from pptx import Presentation

from services.vector_store import add_document_to_vector_store

async def extract_text_from_pdf(file_path: str) -> tuple[str, int]:
    """Extract text from PDF"""
    text = ""
    page_count = 0

    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        page_count = len(reader.pages)
        for page in reader.pages:
            text += page.extract_text() or ""

    return text, page_count

async def extract_text_from_docx(file_path: str) -> tuple[str, int]:
    """Extract text from DOCX"""
    doc = docx.Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text, len(doc.paragraphs)

async def extract_text_from_pptx(file_path: str) -> tuple[str, int]:
    """Extract text from PPTX"""
    prs = Presentation(file_path)
    text = ""
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text, len(prs.slides)

async def extract_text_from_txt(file_path: str) -> tuple[str, int]:
    """Extract text from plain text file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    return text, 1

async def process_document(file_path: str, filename: str, doc_id: str, kb_id: str = None) -> Dict[str, Any]:
    """Process document and extract text"""
    ext = os.path.splitext(filename)[1].lower()

    # Extract text based on file type
    if ext == '.pdf':
        text, page_count = await extract_text_from_pdf(file_path)
    elif ext == '.docx':
        text, page_count = await extract_text_from_docx(file_path)
    elif ext == '.pptx':
        text, page_count = await extract_text_from_pptx(file_path)
    elif ext in ['.txt', '.md']:
        text, page_count = await extract_text_from_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    # Chunk the text
    chunks = await chunk_text(text, chunk_size=1000, overlap=100)

    # Store chunks and create embeddings (will be done by vector service)
    # For now return metadata
    return {
        "doc_id": doc_id,
        "filename": filename,
        "text": text[:1000],  # First 1000 chars for preview
        "chunks": len(chunks),
        "page_count": page_count,
        "kb_id": kb_id
    }

async def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100) -> list[str]:
    """Split text into overlapping chunks"""
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        # Try to break at sentence boundary
        if end < len(text):
            last_period = chunk.rfind('.')
            last_newline = chunk.rfind('\n')
            break_point = max(last_period, last_newline)
            if break_point > chunk_size // 2:
                end = start + break_point + 1
                chunk = text[start:end]

        chunks.append(chunk.strip())
        start = end - overlap

    return chunks
