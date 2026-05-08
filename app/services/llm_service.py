import requests
from typing import List, Optional
from app.core.config import settings


class LlmService:

    def __init__(self):
        self.api_key = settings.MODEL_API_KEY
        self.base_url = settings.MODEL_BASE_URL
        self.model = settings.MODEL_NAME

    def chat(self, messages: List[dict], temperature: float = 0.7) -> str:
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }
        resp = requests.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]

    def generate_answer(self, context: str, query: str) -> str:
        prompt = f"""你是一个专业的问答助手。请基于以下信息回答问题。

参考信息：
{context}

问题：{query}

请根据参考信息回答问题。如果参考信息不足以回答问题，请如实说明。
回答："""

        messages = [
            {"role": "system", "content": "你是一个专业的问答助手，基于给定信息回答问题。"},
            {"role": "user", "content": prompt}
        ]

        return self.chat(messages)
