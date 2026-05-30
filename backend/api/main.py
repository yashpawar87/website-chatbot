import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import chat

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="Website RAG Chatbot API",
    description="API for the Website RAG Chatbot",
    version="1.0.0"
)

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, tags=["chat"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
