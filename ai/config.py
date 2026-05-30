import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class AIConfig(BaseSettings):
    groq_api_key: str = ""
    embedding_model: str = "BAAI/bge-large-en-v1.5"
    llm_model: str = "llama-3.3-70b-versatile"
    chunk_size: int = 1000
    chunk_overlap: int = 150
    qdrant_path: str = "data/qdrant_index"
    qdrant_collection_name: str = "website_knowledge"
    wordpress_url: str = "https://baellchen.com"
    
    # LangSmith tracing
    langchain_tracing_v2: str = "false"
    langchain_endpoint: str = "https://api.smith.langchain.com"
    langchain_api_key: str = ""
    langchain_project: str = "website_chatbot"

    class Config:
        env_file = ".env"
        extra = "ignore"

ai_config = AIConfig()
