from config import chunk_size, overlap
from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text: str) -> list:
    text_spliter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )
    
    return text_spliter.split_text(text)

