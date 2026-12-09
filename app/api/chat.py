import traceback
from fastapi import APIRouter, HTTPException
from httpx2 import request
from pydantic import BaseModel, Field

from app.services.llm import generate_response

router = APIRouter(prefix="/api/v1", tags=["Chat"])

class ChatRequest(BaseModel):
    message:str 
class ChatResponse(BaseModel):
    reply : str

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(payload:ChatRequest):
    try:
        reply = await generate_response(payload.message)
        return ChatResponse(reply=reply)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="AI services are currently unavailable. Please try again later."
        )