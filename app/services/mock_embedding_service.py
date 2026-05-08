import random
from typing import List
from app.core.config import settings


class MockEmbeddingService:
    def embed(self, text: str) -> List[float]:
        # 生成 1024 维的随机向量
        return [random.uniform(-1, 1) for _ in range(1024)]

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        return [self.embed(text) for text in texts]
