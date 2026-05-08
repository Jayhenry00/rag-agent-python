# rag-agent-ai-v2/app/services/embedding_service.py
import requests
from typing import List
from app.core.config import settings
import logging
logger = logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self):
        self.api_key = settings.MODEL_API_KEY
        self.base_url = "https://dashscope.aliyuncs.com/api/v1"
        self.model = settings.EMBEDDING_MODEL

    def embed(self, text: str) -> List[float]:
        """单文本向量化（符合阿里云格式）"""
        if not text.strip():
            raise ValueError("Text cannot be empty")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # 关键修正：使用 texts 数组包裹
        payload = {
            "model": self.model,
            "input": {"texts": [text]}
        }
        logger.debug(f"Request payload: {payload}")

        try:
            response = requests.post(
                f"{self.base_url}/services/embeddings/text-embedding/text-embedding",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            return data["output"]["embeddings"][0]["embedding"]
            
        except requests.exceptions.RequestException as e:
            error_detail = response.text if 'response' in locals() else str(e)
            raise ValueError(f"Qwen Embedding error: {error_detail}")

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """批量文本向量化（符合阿里云格式）"""
        if not texts:
            return []

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # 关键修正：使用 texts 数组包裹
        payload = {
            "model": self.model,
            "input": {"texts": texts}
        }
        logger.debug(f"Request payload: {payload}")

        try:
            response = requests.post(
                f"{self.base_url}/services/embeddings/text-embedding/text-embedding",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            return [item["embedding"] for item in data["output"]["embeddings"]]
            
        except requests.exceptions.RequestException as e:
            error_detail = response.text if 'response' in locals() else str(e)
            raise ValueError(f"Qwen Batch Embedding error: {error_detail}")
