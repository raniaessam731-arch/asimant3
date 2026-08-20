import os
from typing import List
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from src.core.factories import ModelFactory
from src.logging.logger import logger

class FAISSManager:
    def __init__(self, index_path: str = "./faiss_index"):
        self.index_path = index_path
        self.embeddings = ModelFactory.get_embeddings()
        self.vector_store = None
        self._load_or_create()

    def _load_or_create(self):
        if os.path.exists(self.index_path):
            try:
                self.vector_store = FAISS.load_local(
                    self.index_path, 
                    self.embeddings, 
                    allow_dangerous_deserialization=True
                )
                logger.info("Existing FAISS index loaded successfully.")
            except Exception as e:
                logger.error(f"Error loading FAISS index: {e}")
                self.vector_store = None
        else:
            logger.info("No FAISS index found. Ready for new documents.")

    def add_documents(self, documents: List[Document]):
        if not documents:
            return
        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
        else:
            self.vector_store.add_documents(documents)
        
        self.vector_store.save_local(self.index_path)
        logger.info(f"Added {len(documents)} documents to FAISS index.")

    def get_retriever(self, k: int = 4):
        if self.vector_store is None:
            raise ValueError("FAISS index is empty. Please upload documents first.")
        return self.vector_store.as_retriever(search_kwargs={"k": k})