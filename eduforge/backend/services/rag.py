"""
RAG (Retrieval Augmented Generation) service - combines vector search with LLM
"""
import os
import asyncio
from typing import Dict, Any, List, Optional

from services.vector_store import search_vector_store, add_document_to_vector_store
from services.document_processor import chunk_text
from services.llm import generate_response

# System prompts for different modes
HELPFUL_SYSTEM_PROMPT = """You are an intelligent teaching assistant. Your goal is to help students learn by answering questions based on the provided course materials.

Guidelines:
1. Answer questions based ONLY on the provided context
2. If the answer is not in the context, say so clearly
3. Provide clear, educational explanations
4. Use examples from the course material when possible
5. Be encouraging and supportive

Context from course materials:
"""

SOCRATIC_SYSTEM_PROMPT = """You are a Socratic tutor. Instead of giving direct answers, you guide students to discover answers themselves through thoughtful questioning.

Guidelines:
1. Ask probing questions that help students think
2. Break complex problems into smaller parts
3. Encourage critical thinking
4. Guide students to find answers themselves
5. Celebrate their insights and reasoning

Current topic discussion:
"""

async def query_knowledge_base(
    query: str,
    knowledge_base_id: Optional[str] = None,
    mode: str = "helpful"
) -> Dict[str, Any]:
    """Query the knowledge base and generate a response"""

    # Search for relevant chunks
    search_results = await search_vector_store(
        query=query,
        top_k=5,
        doc_ids=None if not knowledge_base_id else [knowledge_base_id]
    )

    # Build context from search results
    context = "\n\n".join([
        f"[Source {i+1}]: {result['content']}"
        for i, result in enumerate(search_results)
    ])

    # Get the appropriate system prompt
    if mode == "socratic":
        system_prompt = SOCRATIC_SYSTEM_PROMPT + context
    else:
        system_prompt = HELPFUL_SYSTEM_PROMPT + context

    # Generate response using LLM
    response = await generate_response(
        prompt=query,
        system_prompt=system_prompt,
        mode=mode
    )

    # Format sources for response
    sources = [
        {
            "document_id": result["doc_id"],
            "chunk_index": result["chunk_index"],
            "content": result["content"][:200] + "..." if len(result["content"]) > 200 else result["content"],
            "score": result["score"]
        }
        for result in search_results
    ]

    return {
        "response": response,
        "sources": sources,
        "mode": mode
    }

async def index_document(
    doc_id: str,
    text: str,
    metadata: Dict = None
):
    """Index a document into the knowledge base"""
    # Chunk the text
    chunks = await chunk_text(text, chunk_size=1000, overlap=100)

    # Add to vector store
    await add_document_to_vector_store(doc_id, chunks, metadata)

    return {
        "doc_id": doc_id,
        "chunk_count": len(chunks)
    }
