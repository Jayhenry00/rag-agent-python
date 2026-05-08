from fastapi import APIRouter
from app.models.response_models import BaseResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=BaseResponse)
def health_check():
    return BaseResponse(success=True, message="ok")
