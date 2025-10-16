from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    """
    Application configuration loaded from environment or .env file.
    """
    app_name: str = "Qlerify Starter FastAPI"
    app_version: str = "0.1.0"
    router_package: str = "app.routers"
    router_exclude: List[str] = []

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
