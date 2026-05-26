"""
Vector Store — ChromaDB setup and collection management.
"""
import chromadb
from typing import Any


# chromadb.Client is a factory function in this version, not a class.
# Using Any avoids a TypeError with the | union operator on Python 3.13.
_client: Any = None


def get_chroma_client(persist_dir: str = "./chroma_db") -> Any:
    """Return a persistent ChromaDB client (singleton)."""
    global _client
    if _client is None:
        _client = chromadb.PersistentClient(path=persist_dir)
    return _client


def get_vector_store(
    collection_name: str = "code_patterns",
    persist_dir: str = "./chroma_db",
):
    """Return (or create) a ChromaDB collection."""
    client = get_chroma_client(persist_dir)
    return client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"},
    )
