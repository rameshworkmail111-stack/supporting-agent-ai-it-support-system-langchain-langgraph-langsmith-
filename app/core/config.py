
# app/core/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application Configuration
    APP_NAME: str = "Supporting Agent"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"

    # LLM Provider
    OPENAI_API_KEY: str = ""

    # LangSmith Configuration
    LANGSMITH_TRACING: bool = False
    LANGSMITH_API_KEY: str = ""
    LANGSMITH_PROJECT: str = "supporting-agent-development"

    # API Keys and models
    GOOGLE_API_KEY: str = ""
    GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-001"

    GEMINI_MODEL: str = "gemini-3.8-flash"

    # Database Configuration
    DATABASE_URL: str = ""

    # ChromaDB Configuration
    CHROMA_PERSIST_DIRECTORY: str = "./chroma_db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )


# Create a centralized settings instance
settings = Settings()
