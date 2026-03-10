"""
Vector store service - handles embeddings and vector database operations
"""
import os
import numpy as np
from typing import List, Dict, Any, Optional
import hashlib
import json

# In-memory vector store (for MVP)
# In production, replace with Qdrant or Milvus
class VectorStore:
    def __init__(self):
        self.vectors = {}  # doc_id -> list of chunks
        self.embeddings = {}
        self.metadata = {}

    def add_chunks(self, doc_id: str, chunks: List[str], metadata: Dict = None):
        """Add chunks to the vector store"""
        self.vectors[doc_id] = chunks

        # Generate simple hash-based embeddings for now
        # In production, use sentence-transformers
        self.embeddings[doc_id] = [self._simple_embedding(chunk) for chunk in chunks]
        self.metadata[doc_id] = metadata or {}

    def _simple_embedding(self, text: str) -> np.ndarray:
        """Generate a simple hash-based embedding"""
        # Create a deterministic embedding from text hash
        hash_obj = hashlib.sha256(text.encode())
        hash_bytes = hash_obj.digest()

        # Convert to numpy array and normalize
        arr = np.frombuffer(hash_bytes[:32], dtype=np.uint8)
        arr = arr.astype(np.float32)
        arr = arr / (np.linalg.norm(arr) + 1e-8)

        # Pad to 384 dimensions (standard embedding size)
        result = np.zeros(384)
        result[:32] = arr

        return result

    def search(self, query: str, top_k: int = 5, doc_ids: List[str] = None) -> List[Dict]:
        """Search for similar chunks"""
        query_embedding = self._simple_embedding(query)

        # Get all embeddings to search
        if doc_ids:
            search_docs = {k: v for k, v in self.embeddings.items() if k in doc_ids}
        else:
            search_docs = self.embeddings

        results = []

        for doc_id, embeddings in search_docs.items():
            for i, emb in enumerate(embeddings):
                # Cosine similarity
                similarity = np.dot(query_embedding, emb)

                results.append({
                    "doc_id": doc_id,
                    "chunk_index": i,
                    "content": self.vectors[doc_id][i],
                    "score": float(similarity),
                    "metadata": self.metadata.get(doc_id, {})
                })

        # Sort by similarity and return top_k
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]

    def delete(self, doc_id: str):
        """Delete a document's chunks"""
        if doc_id in self.vectors:
            del self.vectors[doc_id]
        if doc_id in self.embeddings:
            del self.embeddings[doc_id]
        if doc_id in self.metadata:
            del self.metadata[doc_id]

# Global vector store instance
vector_store = VectorStore()

async def add_document_to_vector_store(doc_id: str, chunks: List[str], metadata: Dict = None):
    """Add a document's chunks to the vector store"""
    vector_store.add_chunks(doc_id, chunks, metadata)

async def search_vector_store(query: str, top_k: int = 5, doc_ids: List[str] = None) -> List[Dict]:
    """Search the vector store"""
    return vector_store.search(query, top_k, doc_ids)

async def delete_from_vector_store(doc_id: str):
    """Delete a document from the vector store"""
    vector_store.delete(doc_id)

def get_vector_store():
    """Get the global vector store instance"""
    return vector_store
