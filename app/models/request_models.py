from pydantic import BaseModel, Field
from typing import Optional


class IndexRequest(BaseModel):
    file_path: str
    chunk_size: Optional[int] = 600
    chunk_overlap: Optional[int] = 100


class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3


class QueryRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3
