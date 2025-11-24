"""
FastAPI Backend for Role-Based Onboarding Chatbot
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from contextlib import asynccontextmanager
import uvicorn

from auth import authenticate_user, get_user_by_email
from rag import get_answer_with_rag, initialize_vector_stores
from mcp_tools import log_question_to_sheet, initialize_sheet

# Session storage (basit in-memory, production'da Redis kullanılmalı)
active_sessions = {}


# Request/Response Models
class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    success: bool
    message: str
    user: Optional[dict] = None
    session_token: Optional[str] = None


class ChatRequest(BaseModel):
    question: str
    session_token: Optional[str] = None
    user_email: Optional[str] = None  # Alternatif: direkt email gönderme


class ChatResponse(BaseModel):
    answer: str
    confidence_score: float
    is_confident: bool
    logged: bool = False


# Lifespan event (FastAPI 0.115+ - replaces deprecated on_event)
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Uygulama başlatıldığında ve kapatıldığında çalışır."""
    # Startup
    print("Initializing vector stores...")
    initialize_vector_stores()
    
    print("Initializing Google Sheet...")
    try:
        initialize_sheet()
    except Exception as e:
        print(f"Warning: Google Sheets initialization failed: {e}")
        print("Chatbot will continue to work, but logging to Google Sheets will be disabled.")
    
    print("Application started successfully!")
    
    yield  # Uygulama çalışırken burada bekler
    
    # Shutdown (gerekirse cleanup kodları buraya)
    print("Application shutting down...")


app = FastAPI(
    title="HR Onboarding Chatbot API",
    description="Role-based onboarding chatbot with RAG and MCP integration",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production'da spesifik origin'ler kullanılmalı
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Endpoints
@app.post("/api/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    Kullanıcı girişi yapar ve session token döner.
    """
    user = authenticate_user(request.email, request.password)
    
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    
    # Basit session token (production'da JWT kullanılmalı)
    import hashlib
    session_token = hashlib.md5(
        f"{request.email}{request.password}".encode()
    ).hexdigest()
    
    # Session'ı kaydet
    active_sessions[session_token] = user
    
    return LoginResponse(
        success=True,
        message="Login successful",
        user=user,
        session_token=session_token
    )


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chatbot ile konuşma endpoint'i.
    Kullanıcı rolüne göre RAG pipeline çalıştırır.
    """
    # Kullanıcı bilgisini al
    user = None
    
    if request.session_token:
        user = active_sessions.get(request.session_token)
    elif request.user_email:
        user = get_user_by_email(request.user_email)
    
    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not authenticated. Please login first."
        )
    
    # RAG ile cevap al
    role_key = user["role_key"]
    answer, score, is_confident = get_answer_with_rag(role_key, request.question)
    
    # Eğer güvenilir değilse Google Sheet'e logla
    logged = False
    if not is_confident:
        logged = log_question_to_sheet(
            user_email=user["email"],
            user_role=role_key,
            question=request.question,
            retrieval_score=score,
            response_type="no_context" if score < 0.3 else "low_confidence"
        )
    
    return ChatResponse(
        answer=answer,
        confidence_score=round(score, 3),
        is_confident=is_confident,
        logged=logged
    )


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "HR Onboarding Chatbot API"
    }


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "HR Onboarding Chatbot API",
        "version": "1.0.0",
        "endpoints": {
            "login": "/api/login",
            "chat": "/api/chat",
            "health": "/api/health"
        }
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


