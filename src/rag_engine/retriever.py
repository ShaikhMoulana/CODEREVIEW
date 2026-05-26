"""
RAG Retriever — Query the vector store for similar code patterns.
"""
from src.rag_engine.vector_store import get_vector_store


def retrieve_similar(query: str, n_results: int = 5) -> list[dict]:
    """Retrieve the most similar code chunks for a given query."""
    collection = get_vector_store()
    results = collection.query(query_texts=[query], n_results=n_results)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    return [
        {"document": doc, "metadata": meta, "distance": dist}
        for doc, meta, dist in zip(documents, metadatas, distances)
    ]
