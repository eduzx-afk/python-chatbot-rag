import logging
from datetime import datetime

from fastapi import FastAPI, HTTPException, UploadFile
from pydantic import BaseModel

from config import settings
from pybot.embeddings.embedder import EmbeddingError, TextEmbedder
from pybot.generation.llm import LLM, LLMError
from pybot.ingestion.chunking import TextChunker
from pybot.ingestion.loaders import TextExtractor, UnsupportedFileTypeError
from pybot.retrieval.vector_store import VectorStore

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()


class ChatRequest(BaseModel):
    msg: str


class ChatResponse(BaseModel):
    response: str
    context_used: bool
    sources: list[str] = []


@app.post("/chat", response_model=ChatResponse)
def send_message(request: ChatRequest):
    try:
        collection = VectorStore("documents")
        embedder = TextEmbedder(settings.embedding_model, settings.embedding_url)
        vector_query = embedder.embed_text(request.msg)
        search_results = collection.query_to_collection(vector_query)
        documents = search_results.get("documents", [[]])[0]
        metadatas = search_results.get("metadatas", [[]])[0]
        sources = [m.get("filename", "unknown") for m in metadatas]

        context = "\n".join(documents) if documents else ""
        message = (
            f"Context:\n{context}\n\nMessage:\n{request.msg}"
            if context
            else request.msg
        )

        logger.info(message)

        llama = LLM(settings.model_name, settings.model_url)

        payload = llama.build_payload(message)
        response = llama.call_llm(payload)

        return ChatResponse(
            response=response, context_used=bool(context), sources=sources
        )

    except LLMError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except EmbeddingError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/upload")
def upload_file(file: UploadFile):
    try:
        loader = TextExtractor(file)
        text = loader.read_file()
        chunker = TextChunker(settings.chunk_size, settings.chunk_overlap)
        chunks = chunker.chunk_text(text)

        embedder = TextEmbedder(settings.embedding_model, settings.embedding_url)
        collection = VectorStore("documents")

        upload_at = datetime.now().isoformat()

        for i, chunk in enumerate(chunks):
            vector_chunk = embedder.embed_text(chunk)
            metadata = {
                "filename": file.filename,
                "content_type": file.content_type,
                "chunk_index": i,
                "total_chunks": len(chunks),
                "upload_at": upload_at,
            }
            collection.add_to_collection(vector_chunk, metadata)

        return {
            "message": "Upload ended well.",
            "text_length": len(text),
            "chunks_created": len(chunks),
        }

    except EmbeddingError as e:
        raise HTTPException(status_code=502, detail=str(e))
    except UnsupportedFileTypeError as e:
        raise HTTPException(status_code=415, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
