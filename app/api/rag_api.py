from fastapi import APIRouter
from app.models.request_models import IndexRequest, SearchRequest, QueryRequest
from app.models.response_models import IndexResponse, SearchResponse, QueryResponse, ChunkInfo
from app.services.rag_service import RagService

router = APIRouter(prefix="/rag", tags=["rag"])

_rag_service: RagService = None


def _get_service():
    global _rag_service
    if _rag_service is None:
        _rag_service = RagService()
    return _rag_service


@router.post("/index", response_model=IndexResponse)
def index_document(req: IndexRequest):
    try:
        service = _get_service()
        chunks_count = service.index_file(req.file_path, req.chunk_size, req.chunk_overlap)
        return IndexResponse(
            success=True,
            message=f"Successfully indexed {chunks_count} chunks from {req.file_path}",
            chunks_count=chunks_count
        )
    except FileNotFoundError as e:
        return IndexResponse(success=False, message=str(e), chunks_count=0)
    except Exception as e:
        return IndexResponse(success=False, message=str(e), chunks_count=0)


@router.post("/search", response_model=SearchResponse)
def search(req: SearchRequest):
    try:
        service = _get_service()
        chunks = service.search(req.query, req.top_k)
        chunk_infos = [ChunkInfo(**c) for c in chunks]
        return SearchResponse(success=True, query=req.query, chunks=chunk_infos)
    except Exception as e:
        return SearchResponse(success=False, query=req.query, chunks=[], message=str(e))


@router.post("/query", response_model=QueryResponse)
def query(req: QueryRequest):
    try:
        service = _get_service()
        answer, chunks, token_input, token_output = service.query(req.query, req.top_k)
        chunk_infos = [ChunkInfo(**c) for c in chunks]
        return QueryResponse(
            success=True,
            query=req.query,
            answer=answer,
            sources=chunk_infos,
            token_input=token_input,
            token_output=token_output
        )
    except Exception as e:
        return QueryResponse(success=False, query=req.query, answer=str(e), sources=[])
