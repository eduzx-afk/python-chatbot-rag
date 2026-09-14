from pybot.ingestion.chunking import TextChunker


def test_chunk_text_respects_chunk_size():
    chunker = TextChunker(chunk_size=50, overlap=0)
    text = "HelloWorld " * 100

    chunks = chunker.chunk_text(text)

    assert len(chunks) > 1
    assert all(len(c) < 60 for c in chunks)


def test_chunk_text_empty_string_returns_empty_list():
    chunker = TextChunker(chunk_size=100, overlap=10)
    assert chunker.chunk_text("") == []
