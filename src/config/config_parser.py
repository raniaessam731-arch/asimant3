import os
import yaml
from typing import Dict, Any, cast

def load_config(config_path: str = "config.yml") -> Dict[str, Any]:
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file {config_path} not found.")
    
    with open(config_path, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file)
        if isinstance(data, dict):
            return cast(Dict[str, Any], data)
        return {}

# تعريف الـ Settings/Config Class
class Settings:
    def __init__(self):
        self.raw_config = load_config()
        self.APP_NAME = self.raw_config.get("app_name", "Telecom RAG System")
        self.APP_VERSION = self.raw_config.get("app_version", "1.0.0")
        self.DEBUG = self.raw_config.get("debug", True)

class Config:
    def __init__(self):
        self.env_settings = Settings()

# المتغير اللي كان ناقص وبيعمل الخطأ:
config = Config()