from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Intelligent Book Management System"
    API_V1_STR: str = "/api/v1"
    
    # POSTGRES_USER: str = "postgres"
    # POSTGRES_PASSWORD: str = "password"
    # POSTGRES_SERVER: str = "localhost"
    # POSTGRES_PORT: str = "5432"
    # POSTGRES_DB: str = "book_db"
    
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/book_db"
    
    # Security
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Llama3 / Ollama
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    AI_MODEL_NAME: str = "llama3"

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
