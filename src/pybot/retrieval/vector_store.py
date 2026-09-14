import hashlib

import chromadb

from pybot.embeddings.embedder import TextEmbedding


def stable_id(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class VectorStore:
    def __init__(self, collection_name):
        self.collection_name = collection_name
        self.chroma_client = chromadb.PersistentClient(path="./chroma_data")

    def add_to_collection(self, text_embedding: TextEmbedding, metadata: dict) -> None:
        collection = self.chroma_client.get_or_create_collection(self.collection_name)
        collection.add(
            documents=[text_embedding.text],
            embeddings=[text_embedding.embedding],
            ids=[stable_id(text_embedding.text)],
            metadatas=[metadata],
        )

    def query_to_collection(self, query_embedding: TextEmbedding, n_results: int = 3):
        collection = self.chroma_client.get_or_create_collection(self.collection_name)
        results = collection.query(
            query_embeddings=[query_embedding.embedding], n_results=n_results
        )

        return results
