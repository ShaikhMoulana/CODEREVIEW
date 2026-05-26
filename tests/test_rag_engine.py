"""
Tests for the RAG engine.
"""
from unittest.mock import patch, MagicMock


class TestVectorStore:
    def test_get_vector_store_returns_collection(self, tmp_path):
        from src.rag_engine.vector_store import get_vector_store
        import src.rag_engine.vector_store as vs
        vs._client = None  # reset singleton
        collection = get_vector_store(persist_dir=str(tmp_path))
        assert collection is not None


class TestIndexer:
    def test_index_directory(self, tmp_path):
        # Create a sample Python file
        (tmp_path / "sample.py").write_text("def foo(): pass\n", encoding="utf-8")
        from src.rag_engine import vector_store as vs
        vs._client = None
        with patch("src.rag_engine.indexer.get_vector_store") as mock_store:
            mock_collection = MagicMock()
            mock_store.return_value = mock_collection
            from src.rag_engine.indexer import index_directory
            count = index_directory(tmp_path)
            assert count >= 1


class TestRetriever:
    def test_retrieve_similar(self):
        with patch("src.rag_engine.retriever.get_vector_store") as mock_store:
            mock_collection = MagicMock()
            mock_collection.query.return_value = {
                "documents": [["def foo(): pass"]],
                "metadatas": [[{"file": "a.py", "chunk": 0}]],
                "distances": [[0.1]],
            }
            mock_store.return_value = mock_collection
            from src.rag_engine.retriever import retrieve_similar
            results = retrieve_similar("function definition", n_results=1)
            assert len(results) == 1
            assert "document" in results[0]
