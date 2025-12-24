from pydantic_settings import BaseSettings
from pydantic import Field, validator, AnyHttpUrl
from typing import Optional, List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Intelligent Book Management System"
    API_V1_STR: str = "/api/v1"
    
    # Database
    POSTGRES_USER: str = Field(..., description="PostgreSQL User")
    POSTGRES_PASSWORD: str = Field(..., description="PostgreSQL Password")
    POSTGRES_SERVER: str = Field(..., description="PostgreSQL Server (e.g. localhost)")
    POSTGRES_PORT: str = Field("5432", description="PostgreSQL Port")
    POSTGRES_DB: str = Field(..., description="PostgreSQL DB Name")
    
    DATABASE_URL: Optional[str] = None
    
    @validator("DATABASE_URL", pre=True)
    def assemble_db_connection(cls, v: Optional[str], values: dict) -> str:
        if isinstance(v, str):
            return v
        
        # Build URL from components if not provided explicitly
        return f"postgresql+asyncpg://{values.get('POSTGRES_USER')}:{values.get('POSTGRES_PASSWORD')}@{values.get('POSTGRES_SERVER')}:{values.get('POSTGRES_PORT')}/{values.get('POSTGRES_DB')}"

    # Security
    SECRET_KEY: str = Field(..., description="Secret Key for JWT")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # AI / Llama
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    AI_MODEL_NAME: str = "llama3"

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
