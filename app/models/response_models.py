from pydantic import BaseModel, Field
from typing import List, Optional


class BaseResponse(BaseModel):
    success: bool = True
    message: str = "ok"


class IndexResponse(BaseModel):
    success: bool = True
    message: str = "indexed"
    chunks_count: int = 0


class ChunkInfo(BaseModel):
    content: str
    score: Optional[float] = None
    metadata: Optional[dict] = None


class SearchResponse(BaseModel):
    success: bool = True
    query: str
    chunks: List[ChunkInfo] = Field(default_factory=list)
    message: str = ""


class QueryResponse(BaseModel):
    success: bool = True
    query: str
    answer: str = ""
    sources: List[ChunkInfo] = Field(default_factory=list)
    token_input: Optional[int] = None
    token_output: Optional[int] = None
