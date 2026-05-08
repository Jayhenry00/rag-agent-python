from typing import List


class MockLlmService:
    def generate_answer(self, context: str, query: str) -> str:
        return f"[Mock LLM] 基于以下上下文回答问题：\n\n上下文摘要：{context[:100]}...\n\n问题：{query}\n\n回答：这是模拟生成的回答，基于给定的上下文信息。实际应用中会调用真实 LLM。"