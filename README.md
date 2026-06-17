# rag-agent-ai-python

一个从零重构的 RAG 问答服务，支持文档入库、相似检索、基于检索的问答生成。

## 当前能力

- FastAPI 服务启动
- `/` 根路径状态检查
- `/health` 健康检查
- `/rag/index` 文档入库（支持 txt/md/pdf）
- `/rag/search` 相似检索
- `/rag/query` RAG 问答（已接入 LLM 生成真实回答）

## 启动步骤

### 1. 创建虚拟环境

```bash
python -m venv .venv
```

### 2. 激活虚拟环境

Windows:

```bash
.venv\Scripts\activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

复制 `.env.example` 为 `.env`，填写你的配置：

```bash
# LLM 配置（用于生成回答）
MODEL_API_KEY=your_api_key
MODEL_BASE_URL=https://api.deepseek.com
MODEL_NAME=deepseek-chat

# Embedding 模型配置
EMBEDDING_MODEL=text-embedding-ada-002

# Milvus 向量库配置
MILVUS_HOST=127.0.0.1
MILVUS_PORT=19530
```

### 5. 启动项目

Windows 可直接运行：

```bash
start.bat
```

或命令行启动：

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

## API 列表

### 健康检查
```
GET /health
```

### 文档入库
```bash
POST /rag/index
Content-Type: application/json

{
  "file_path": "docs/test.txt",
  "chunk_size": 600,
  "chunk_overlap": 100
}
```

### 相似检索
```bash
POST /rag/search
Content-Type: application/json

{
  "query": "什么是 RAG",
  "top_k": 3
}
```

### RAG 问答
```bash
POST /rag/query
Content-Type: application/json

{
  "query": "什么是 RAG",
  "top_k": 3
}
```

响应示例：
```json
{
  "success": true,
  "query": "什么是 RAG",
  "answer": "RAG 是检索增强生成的缩写...",
  "sources": [
    {
      "content": "...",
      "score": 0.92,
      "metadata": {}
    }
  ],
  "token_input": 120,
  "token_output": 60
}
```

## 项目结构

```
rag-agent-ai-v2/
  app/
    main.py
    api/
      health_api.py
      rag_api.py
    core/
      config.py
    models/
      request_models.py
      response_models.py
    services/
      parser_service.py      # 文档解析
      splitter_service.py    # 文本切片
      embedding_service.py   # 向量化
      vector_store_service.py # 向量存储
      llm_service.py         # LLM 调用
      rag_service.py         # RAG 核心链路
    utils/
  tests/
  .env.example
  .gitignore
  requirements.txt
  start.bat
  install.bat
  README.md
```

## 下一步计划

1. 增加 Agent 工具调用能力
2. 增加日志和错误处理
3. 增加测试用例
4. 增加多轮对话支持
