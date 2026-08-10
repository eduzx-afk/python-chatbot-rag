import chromadb

chroma_client = chromadb.Client()

def add_to_collection(txt: str) -> None:
    collection = chroma_client.get_or_create_collection("documents")
    collection.add(documents=[txt], ids=[f"id{collection.count}"])

def query_to_collection(query: str):
    collection = chroma_client.get_or_create_collection("documents")
    results = collection.query(
        query_texts=[query],
        n_results=2
    )

    return results

