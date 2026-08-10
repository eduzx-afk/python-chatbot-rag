from docx import Document
from pypdf import PdfReader 
from fastapi import UploadFile

def extract_from_pdf(file: UploadFile) -> str:
    reader = PdfReader(file.file)
    text = ""

    for i in range(len(reader.pages)):
        page = reader.pages[i]
        text += page.extract_text()

    return text

def extract_from_docx(file: UploadFile) -> str:
    reader = Document(file.file)
    text = ""

    for i in range(len(reader.paragraphs)):
        paragraph = reader.paragraphs[i].text
        text += paragraph

    return text

async def extract_from_txt(file: UploadFile) -> str:
    raw = await file.read()
    return raw.decode("utf-8")


async def read_file(file: UploadFile) -> str:
    extension = file.content_type

    if extension == "application/pdf":
        return extract_from_pdf(file)
    if extension == "application/docx":
        return extract_from_docx(file)
    else:
        return await extract_from_txt(file)
