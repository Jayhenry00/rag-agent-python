import random
from typing import List, Optional
from app.core.config import settings


class MockVectorStoreService:
    def __init__(self):
        self.data = []  # 模拟存储
        print("[Mock] VectorStoreService initialized (mock mode)")

    def insert(self, vectors: List[List[float]], texts: List[str], metadatas: Optional[List[dict]] = None):
        if metadatas is None:
            metadatas = [{} for _ in vectors]
        
        for vec, text, meta in zip(vectors, texts, metadatas):
            self.data.append({
                "vector": vec,
                "text": text,
                "metadata": meta
            })
        
        print(f"[Mock] Inserted {len(vectors)} chunks")

    def search(self, query_vector: List[float], top_k: int = 3) -> List[dict]:
        if not self.data:
            return []
        
        # 模拟相似度计算（随机）
        results = []
        for i, item in enumerate(self.data[:min(top_k, len(self.data))]):
            results.append({
                "content": item["text"],
                "score": random.uniform(0.7, 0.95),
                "metadata": item["metadata"]
            })
        
        print(f"[Mock] Search returned {len(results)} results")
        return results
