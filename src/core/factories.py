from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from src.config.config_parser import config
from src.logging.logger import logger

class ModelFactory:
    _embeddings_instance = None
    _llm_instance = None

    @classmethod
    def get_embeddings(cls):
        if cls._embeddings_instance is None:
            model_config = config.models.get("embeddings", {})
            provider = model_config.get("provider")
            model_name = model_config.get("model_name")

            logger.info(f"Initializing Embeddings Model: Provider={provider}, Model={model_name}")

            if provider == "openai":
                cls._embeddings_instance = OpenAIEmbeddings(
                    model=model_name,
                    api_key=config.env_settings.OPENAI_API_KEY
                )
            else:
                raise ValueError(f"Unsupported Embeddings Provider: {provider}")

        return cls._embeddings_instance

    @classmethod
    def get_llm(cls):
        if cls._llm_instance is None:
            model_config = config.models.get("llm", {})
            provider = model_config.get("provider")
            model_name = model_config.get("model_name")
            temperature = model_config.get("temperature", 0.0)

            logger.info(f"Initializing LLM Model: Provider={provider}, Model={model_name}")

            if provider == "openai":
                cls._llm_instance = ChatOpenAI(
                    model=model_name,
                    temperature=temperature,
                    api_key=config.env_settings.OPENAI_API_KEY
                )
            else:
                raise ValueError(f"Unsupported LLM Provider: {provider}")

        return cls._llm_instance