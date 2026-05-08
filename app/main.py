from fastapi import FastAPI
from app.core.config import settings
from app.api.health_api import router as health_router
from app.api.rag_api import router as rag_router

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    description="RAG Agent AI V2"
)

app.include_router(health_router)
app.include_router(rag_router)


@app.get("/")
def root():
    return {
        "success": True,
        "message": f"{settings.APP_NAME} is running"
    }
