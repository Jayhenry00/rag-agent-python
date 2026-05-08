from pymilvus import (
    connections,
    FieldSchema,
    CollectionSchema,
    DataType,
    Collection,
    utility
)
from app.core.config import settings


class VectorStoreService:
    def __init__(self):
        self.collection_name = settings.MILVUS_COLLECTION
        self.dim = None
        self._connect()

    def _connect(self):
        connections.connect(
            alias="default",
            host=settings.MILVUS_HOST,
            port=settings.MILVUS_PORT
        )

    def init_collection(self, dim: int):
        self.dim = dim
        if utility.has_collection(self.collection_name):
            return Collection(self.collection_name)

        fields = [
            FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
            FieldSchema(name="kb_id", dtype=DataType.INT64),
            FieldSchema(name="document_id", dtype=DataType.INT64),
            FieldSchema(name="document_name", dtype=DataType.VARCHAR, max_length=255),
            FieldSchema(name="content", dtype=DataType.VARCHAR, max_length=65535),
            FieldSchema(name="vector", dtype=DataType.FLOAT_VECTOR, dim=dim)  # 关键修正：字段名必须为 vector
        ]

        schema = CollectionSchema(fields, description="RAG document chunks")
        collection = Collection(name=self.collection_name, schema=schema)

        # 先返回集合，索引在插入数据后创建
        return collection
        return collection

    def get_collection(self):
        if not utility.has_collection(self.collection_name):
            raise ValueError(f"Collection not found: {self.collection_name}")
        collection = Collection(self.collection_name)
        # 不自动加载，由调用方控制
        return collection

    def insert_chunks(self, kb_id: int, document_id: int, document_name: str, chunks: list[str], embeddings: list[list[float]]):
        if not chunks:
            return 0

        if len(chunks) != len(embeddings):
            raise ValueError("chunks size not match embeddings size")

        # 动态获取实际维度（关键修复）
        actual_dim = len(embeddings[0])
        if self.dim is None:
            self.dim = actual_dim
        elif self.dim != actual_dim:
            # 如果维度不匹配，重建集合
            from pymilvus import utility
            utility.drop_collection(self.collection_name)
            self.dim = actual_dim

        collection = self.init_collection(dim=self.dim)
        # 重构为字典列表格式（字段名必须匹配 schema）
        entities = []
        for i in range(len(chunks)):
            entity = {
                "kb_id": kb_id,
                "document_id": document_id,
                "document_name": document_name,
                "content": chunks[i],
                "vector": embeddings[i]  # 字段名必须与 schema 中的 vector 完全一致
            }
            entities.append(entity)
        
        collection.insert(entities)
        collection.flush()
        
        # 插入后创建 FLAT 索引（无需等待构建）
        index_params = {
            "metric_type": "L2",
            "index_type": "FLAT",
            "params": {}
        }
        collection.create_index(field_name="vector", index_params=index_params)
        collection.load()
        return len(chunks)

    def search(self, kb_id: int, query_vector: list[float], top_k: int = 3) -> list[dict]:
        collection = self.get_collection()
        
        # 确保集合已加载
        try:
            collection.load()
        except Exception as e:
            if "index doesn't exist" in str(e):
                # 如果索引不存在，尝试重建
                if self.dim is not None:
                    collection = self.init_collection(self.dim)
                else:
                    raise

        # 关键修改点：搜索参数与索引一致
        search_params = {
            "metric_type": "L2",  # 必须与 create_index 时的 metric_type 相同
            "params": {"nprobe": 10}
        }

        expr = f"kb_id == {kb_id}"
        results = collection.search(
            data=[query_vector],
            anns_field="vector",
            param=search_params,
            limit=top_k,
            expr=expr,
            output_fields=["document_name", "content"]  # 关键：指定返回字段
        )

        # 调试：打印原始结果
        print(f"Raw search results: {results}")
        
        return [
            {
                "document_name": hit.entity.get("document_name"),
                "content": hit.entity.get("content"),
                "score": hit.score,
            }
            for hits in results
            for hit in hits
        ]
