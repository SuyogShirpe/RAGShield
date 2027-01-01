
from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services import chat_service


router = APIRouter(
    prefix = "/chat",
    tags = ["Chat"]
)

@router.post("", response_model= ChatResponse)
def chat(request: ChatRequest):
    return chat_service.generate_answer(request)