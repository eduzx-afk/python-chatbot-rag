from pybot.embeddings.embedder import TextEmbedding
from pybot.retrieval.vector_store import VectorStore, stable_id


def test_stable_id_is_deterministic():
    assert stable_id("same text") == stable_id("same text")
    assert stable_id("banana") != stable_id("apple")


def test_add_and_query_collection(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    store = VectorStore("test_collection")
    embedding = TextEmbedding(txt="python is great", embedding=[0.1, 0.2, 0.3])
    store.add_to_collection(embedding, metadata={"filename": "file.txt"})

    query = TextEmbedding(txt="query", embedding=[0.1, 0.2, 0.3])
    results = store.query_to_collection(query, n_results=1)

    assert results["documents"][0][0] == "python is great"
    assert results["metadatas"][0][0]["filename"] == "file.txt"
