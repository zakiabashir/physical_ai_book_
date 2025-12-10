"""Configuration module for RAG chatbot system"""
import os
from typing import Optional
from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """Application settings with validation"""

    # Database Configuration
    neon_connection_string: str = Field(..., env="NEON_CONNECTION_STRING")
    qdrant_url: str = Field(..., env="QDRANT_URL")
    qdrant_api_key: str = Field(..., env="QDRANT_API_KEY")

    # AI Service APIs
    cohere_api_key: str = Field(..., env="COHERE_API_KEY")
    gemini_api_key: str = Field(..., env="GEMINI_API_KEY")

    # Collection Settings
    collection_name: str = Field(default="humanoid_ai_book", env="COLLECTION_NAME")
    embed_model: str = Field(default="embed-multilingual-v3.0", env="EMBED_MODEL")
    embed_dimensions: int = Field(default=1024, description="Cohere multilingual v3 dimensions")

    # Scraping Configuration
    sitemap_url: str = Field(..., env="SITEMAP_URL")
    max_chunk_chars: int = Field(default=1000, env="MAX_CHUNK_CHARS")
    chunk_overlap: int = Field(default=100, env="CHUNK_OVERLAP")

    # Search Configuration
    default_search_limit: int = Field(default=5, env="DEFAULT_SEARCH_LIMIT")
    similarity_threshold: float = Field(default=0.7, env="SIMILARITY_THRESHOLD")

    # Performance Settings
    request_timeout: int = Field(default=30, env="REQUEST_TIMEOUT")
    max_retries: int = Field(default=3, env="MAX_RETRIES")

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()