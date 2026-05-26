"""
RAG Indexer — Index Python files into ChromaDB vector store.
"""
from pathlib import Path
from src.rag_engine.vector_store import get_vector_store
from src.utils.file_utils import find_source_files


def index_directory(directory: str | Path) -> int:
    """Index all source files in a directory into the vector store. Returns count indexed."""
    collection = get_vector_store()
    files = find_source_files(directory)
    indexed = 0

    for file_path in files:
        try:
            source = Path(file_path).read_text(encoding="utf-8")
            # Split into chunks of ~50 lines
            lines = source.splitlines()
            chunks = [
                "\n".join(lines[i: i + 50])
                for i in range(0, len(lines), 50)
                if lines[i: i + 50]
            ]
            ids = [f"{file_path}::chunk{j}" for j in range(len(chunks))]
            metadatas = [{"file": str(file_path), "chunk": j} for j in range(len(chunks))]
            collection.add(documents=chunks, ids=ids, metadatas=metadatas)
            indexed += len(chunks)
        except Exception:
            continue

    return indexed
