import os
import yaml
from pydantic import BaseModel

class EnvSettings(BaseModel):
    APP_NAME: str = "Telecom RAG API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

class Config:
    def __init__(self, config_path: str = "config.yml"):
        self.env_settings = EnvSettings()
        self.models = {
            "embeddings": {
                "name": "sentence-transformers/all-MiniLM-L6-v2"
            },
            "llm": {
                "name": "gpt-3.5-turbo",
                "temperature": 0.0
            }
        }
        
        if os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f) or {}
                    if "models" in data:
                        self.models = data["models"]
            except Exception:
                pass

config = Config()