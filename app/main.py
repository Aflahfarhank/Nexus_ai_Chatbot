from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.chat import router as chat_router

app = FastAPI(
    title="Nexus AI",
    description="A powerful AI platform for developers and businesses.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)

@app.get("/")
async def home():
    return {
        "message": " welcome to nexus AI",
        "status": "success"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }