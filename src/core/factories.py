from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from src.config.config_parser import config

class ModelFactory:
    @staticmethod
    def get_embeddings():
        embeddings_config = config.models.get("embeddings", {})
        model_name = embeddings_config.get("name", "sentence-transformers/all-MiniLM-L6-v2")
        return HuggingFaceEmbeddings(model_name=model_name)

    @staticmethod
    def get_llm():
        llm_config = config.models.get("llm", {})
        model_name = llm_config.get("name", "gpt-3.5-turbo")
        temperature = llm_config.get("temperature", 0.0)
        return ChatOpenAI(model_name=model_name, temperature=temperature)