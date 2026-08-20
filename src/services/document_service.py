import os
from typing import List
from fastapi import UploadFile
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from src.vectorstore.faiss_manager import FAISSManager
from src.logging.logger import logger

class DocumentService:
    def __init__(self):
        self.vector_manager = FAISSManager()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        self.upload_dir = "./uploaded_docs"
        os.makedirs(self.upload_dir, exist_ok=True)

    async def process_and_store_file(self, file: UploadFile) -> int:
        file_path = os.path.join(self.upload_dir, file.filename)
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        logger.info(f"File saved temporarily at: {file_path}")

        try:
            if file.filename.endswith(".pdf"):
                loader = PyPDFLoader(file_path)
            elif file.filename.endswith(".txt"):
                loader = TextLoader(file_path, encoding="utf-8")
            else:
                raise ValueError("Unsupported file format. Please upload PDF or TXT.")

            documents = loader.load()
            logger.info(f"Loaded {len(documents)} pages/documents from {file.filename}")

            chunks: List[Document] = self.text_splitter.split_documents(documents)
            logger.info(f"Created {len(chunks)} chunks.")

            self.vector_manager.add_documents(chunks)
            return len(chunks)

        finally:
            if os.path.exists(file_path):
                os.remove(file_path)