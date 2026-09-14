import requests


class TextEmbedding:
    def __init__(self, txt: str, embedding: list[float]) -> None:
        self.text = txt
        self.embedding = embedding


class EmbeddingError(Exception):
    def __init__(self, status_code: int, details: str):
        self.status_code = status_code
        self.details = details
        super().__init__(f"Embedding call failed ({status_code}): {details}")


class TextEmbedder:
    def __init__(self, embedding_model, embedding_url):
        self.name = embedding_model
        self.url = embedding_url

    def embed_text(self, txt: str) -> TextEmbedding:
        body = {"model": self.name, "prompt": txt}

        response = requests.post(self.url, json=body)

        if response.status_code != 200:
            raise EmbeddingError(response.status_code, response.text)

        data = response.json()
        embedding = data["embedding"]

        return TextEmbedding(txt=txt, embedding=embedding)
