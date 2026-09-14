import pytest

from pybot.embeddings.embedder import EmbeddingError, TextEmbedder


class FakeResponse:
    def __init__(self, status_code, json_data, text=""):
        self.status_code = status_code
        self.json_data = json_data
        self.text = text


def test_embed_text_sucess(mocker):
    fake_response = FakeResponse(200, {"embedding": [0.1, 0.2, 0.3]})
    mocker.patch("pybot.embeddings.embedder.requests.post", return_value=fake_response)

    embedder = TextEmbedder("nomic-embed-text", "http://fake-url")
    result = embedder.embed_text("hello world")

    assert result.text == "hello world"
    assert result.embedding == [0.1, 0.2, 0.3]


def test_embed_text_raises_on_error_status(mocker):
    fake_response = FakeResponse(500, {}, text="internal error")
    mocker.patch("pybot.embeddings.embedder.requests.post", return_value=fake_response)

    embedder = TextEmbedder("nomic-embed-text", "http://fake-url")

    with pytest.raises(EmbeddingError) as exc_info:
        embedder.embed_text("hello world")

    assert exc_info.value.status_code == 500
