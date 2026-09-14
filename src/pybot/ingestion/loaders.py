from docx import Document
from fastapi import UploadFile
from pypdf import PdfReader


class UnsupportedFileTypeError(Exception):
    def __init__(self, content_type: str | None):
        self.content_type = content_type
        super().__init__(f"Unsupported file type: {content_type}")


SUPPORTED_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/docx",
    "text/plain",
}


class TextExtractor:
    def __init__(self, file: UploadFile):
        self.file = file

    def extract_from_pdf(self) -> str:
        reader = PdfReader(self.file.file)
        text = ""

        for i in range(len(reader.pages)):
            page = reader.pages[i]
            text += page.extract_text() + "\n"

        return text.strip()

    def extract_from_docx(self) -> str:
        reader = Document(self.file.file)
        text = ""

        for i in range(len(reader.paragraphs)):
            paragraph = reader.paragraphs[i].text
            text += paragraph + "\n"

        return text.strip()

    def extract_from_txt(self) -> str:
        raw = self.file.file.read()
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            raise UnsupportedFileTypeError(self.file.content_type)

    def read_file(self) -> str:
        extension = self.file.content_type

        if extension not in SUPPORTED_TYPES:
            raise UnsupportedFileTypeError(self.file.content_type)

        if extension == "application/pdf":
            return self.extract_from_pdf()
        elif extension in [
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "application/docx",
        ]:
            return self.extract_from_docx()
        else:
            return self.extract_from_txt()
