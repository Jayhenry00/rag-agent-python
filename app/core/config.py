import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "rag-agent-ai-v2")
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", 8001))

    # Mock 模式
    MOCK_MODE: bool = os.getenv("MOCK_MODE", "false").lower() == "true"

    # LLM 配置
    MODEL_API_KEY: str = os.getenv("MODEL_API_KEY", "")
    MODEL_BASE_URL: str = os.getenv("MODEL_BASE_URL", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "")

    # Embedding 配置
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "")

    # Milvus 配置
    MILVUS_HOST: str = os.getenv("MILVUS_HOST", "127.0.0.1")
    MILVUS_PORT: str = os.getenv("MILVUS_PORT", "19530")
    MILVUS_COLLECTION: str = os.getenv("MILVUS_COLLECTION", "rag_chunks_v2")

    # RAG 参数
    DEFAULT_CHUNK_SIZE: int = int(os.getenv("DEFAULT_CHUNK_SIZE", 1000))  # 增大块大小
    DEFAULT_CHUNK_OVERLAP: int = int(os.getenv("DEFAULT_CHUNK_OVERLAP", 50))  # 减少重叠
    DEFAULT_TOP_K: int = int(os.getenv("DEFAULT_TOP_K", 3))


settings = Settings()