from pybot.embeddings.embedder import TextEmbedding
from pybot.generation.llm import LLMError


def test_chat_without_context(client, mocker):
    mocker.patch(
        "pybot.api.routes.TextEmbedder.embed_text",
        return_value=TextEmbedding(txt="query", embedding=[0.1, 0.2]),
    )
    mocker.patch(
        "pybot.api.routes.VectorStore.query_to_collection",
        return_value={"documents": [[]], "metadatas": [[]]},
    )
    mocker.patch("pybot.api.routes.LLM.call_llm", return_value="answer")

    response = client.post("/chat", json={"msg": "query"})

    assert response.status_code == 200
    body = response.json()
    assert body["response"] == "answer"
    assert body["context_used"] is False
    assert body["sources"] == []


def test_chat_llm_failure_returns_502(client, mocker):
    mocker.patch(
        "pybot.api.routes.TextEmbedder.embed_text",
        return_value=TextEmbedding(txt="query", embedding=[0.1, 0.2]),
    )
    mocker.patch(
        "pybot.api.routes.VectorStore.query_to_collection",
        return_value={"documents": [[]], "metadatas": [[]]},
    )
    mocker.patch(
        "pybot.api.routes.LLM.call_llm", side_effect=LLMError(500, "ollama failed")
    )

    response = client.post("/chat", json={"msg": "query"})

    assert response.status_code == 502


def test_upload_rejects_unsupported_file_type(client):
    response = client.post(
        "/upload", files={"file": ("picture.png", b"fake bytes", "image/png")}
    )

    assert response.status_code == 415
