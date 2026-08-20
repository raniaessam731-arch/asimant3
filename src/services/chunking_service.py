from typing import List

def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    chunks: List[str] = []
    start: int = 0
    text_len: int = len(text)

    while start < text_len:
        end: int = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks