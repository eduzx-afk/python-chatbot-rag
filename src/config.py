from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_name: str = "llama3.2:3b"
    model_url: str = "http://localhost:11434/api/chat"
    chunk_size: int = 500
    chunk_overlap: int = 50
    embedding_model: str = "nomic-embed-text:latest"
    embedding_url: str = "http://localhost:11434/api/embeddings"
    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
