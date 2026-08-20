from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from src.core.factories import ModelFactory
from src.vectorstore.faiss_manager import FAISSManager
from src.logging.logger import logger

class RAGService:
    def __init__(self):
        self.llm = ModelFactory.get_llm()
        self.faiss_manager = FAISSManager()
        
        system_prompt = (
            "You are an expert Telecom Engineering Assistant. "
            "Answer the user's question using ONLY the provided context below. "
            "If the answer cannot be deduced from the context, say 'I cannot find this information in the provided documentation.'\n\n"
            "Context:\n{context}"
        )
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}")
        ])

    def answer_query(self, query_text: str) -> dict:
        retriever = self.faiss_manager.get_retriever()
        combine_docs_chain = create_stuff_documents_chain(self.llm, self.prompt)
        rag_chain = create_retrieval_chain(retriever, combine_docs_chain)
        
        logger.info(f"Processing query: {query_text}")
        response = rag_chain.invoke({"input": query_text})
        
        sources = [doc.page_content[:100] + "..." for doc in response.get("context", [])]
        return {
            "query": query_text,
            "answer": response.get("answer", "No answer generated."),
            "sources": sources
        }