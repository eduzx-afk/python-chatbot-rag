from fastapi import FastAPI, UploadFile
from pydantic import BaseModel
from pybot.generation.llm import call_llm, build_payload
from pybot.ingestion.loaders import read_file 
from pybot.ingestion.chunking import chunk_text
from pybot.retrieval.vector_store import add_to_collection, query_to_collection

app = FastAPI()

class ChatRequest(BaseModel):
    msg: str

@app.get('/')
def read_root():
    return {
        "message": "Hii"
    }

@app.post('/chat')
def send_message(request: ChatRequest):
    payload = build_payload(request.msg)
    response = call_llm(payload)
    print(query_to_collection(request.msg))

    return response

@app.post('/upload')
async def upload_file(file: UploadFile):
    text = await read_file(file)
    chunks = chunk_text(text)
    for i in len(chunks):
        add_to_collection(chunks[i])
    return {
        "Length": len(text)
    }
