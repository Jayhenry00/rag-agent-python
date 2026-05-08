from typing import List, Tuple, Optional
from app.services.parser_service import ParserService
from app.services.splitter_service import SplitterService
from app.core.config import settings


class RagService:

    def __init__(self):
        self.parser = ParserService()
        self.splitter = SplitterService()
        
        # Mock 模式判断
        if settings.MOCK_MODE:
            from app.services.mock_embedding_service import MockEmbeddingService
            from app.services.mock_vector_store_service import MockVectorStoreService
            from app.services.mock_llm_service import MockLlmService
            
            self.embedding = MockEmbeddingService()
            self.vector_store = MockVectorStoreService()
            self.llm = MockLlmService()
            print("[RagService] Running in MOCK mode")
        else:
            from app.services.embedding_service import EmbeddingService
            from app.services.vector_store_service import VectorStoreService
            from app.services.llm_service import LlmService
            
            self.embedding = EmbeddingService()
            self.vector_store = VectorStoreService()
            self.llm = LlmService()
            print("[RagService] Running in REAL mode")

    def index_file(self, file_path: str, chunk_size: int = None, chunk_overlap: int = None) -> int:
        # 使用配置的默认值
        if chunk_size is None:
            chunk_size = settings.DEFAULT_CHUNK_SIZE
        if chunk_overlap is None:
            chunk_overlap = settings.DEFAULT_CHUNK_OVERLAP
            
        # 1. 解析文件
        text = self.parser.parse(file_path)

        # 2. 切片
        chunks = self.splitter.split(text, chunk_size, chunk_overlap)

        # 3. 向量化
        vectors = self.embedding.embed_batch(chunks)

        # 4. 存入向量库 (适配新方法签名)
        document_id = hash(file_path) % (10**8)  # 简单生成文档ID
        self.vector_store.insert_chunks(
            kb_id=1,  # 默认知识库ID
            document_id=document_id,
            document_name=file_path.split("/")[-1],
            chunks=chunks,
            embeddings=vectors
        )

        return len(chunks)

    def search(self, query: str, top_k: int = 3) -> List[dict]:
        # 1. 问题向量化
        query_vector = self.embedding.embed(query)

        # 2. 检索 (适配新方法签名)
        chunks = self.vector_store.search(
            kb_id=1,  # 默认知识库ID
            query_vector=query_vector,
            top_k=top_k * 2  # 检索更多结果以便去重筛选
        )

        # 3. 内容去重（避免返回完全相同的内容）
        seen_content = set()
        deduplicated_chunks = []
        for chunk in chunks:
            content = chunk["content"]
            if content not in seen_content:
                seen_content.add(content)
                deduplicated_chunks.append(chunk)
            else:
                # 如果是重复内容，选择分数更高的版本
                existing_index = -1
                for i, existing in enumerate(deduplicated_chunks):
                    if existing["content"] == content:
                        existing_index = i
                        break
                
                if existing_index >= 0 and chunk["score"] < deduplicated_chunks[existing_index]["score"]:
                    # L2距离越小越相似，所以替换为更相似的结果
                    deduplicated_chunks[existing_index] = chunk

        # 返回 top_k 个不重复结果
        return deduplicated_chunks[:top_k]

    def query(self, query: str, top_k: int = 3) -> Tuple[str, List[dict], Optional[int], Optional[int]]:
        # 1. 检索相关 chunks
        chunks = self.search(query, top_k)

        # 2. 拼上下文
        context = "\n\n".join([c["content"] for c in chunks])

        # 3. 调用 LLM 生成回答
        answer = self.llm.generate_answer(context, query)

        # 4. 估算 token (简单版)
        token_input = len(context) // 4
        token_output = len(answer) // 4

        return answer, chunks, token_input, token_output
