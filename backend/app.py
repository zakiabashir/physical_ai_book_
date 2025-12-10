"""
FastAPI application for the enhanced RAG chatbot
This file shows how to integrate the chatbot with FastAPI
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uuid
import json

from agent_v2 import run_chat, get_chat_history, get_session_stats

# Initialize FastAPI app
app = FastAPI(
    title="Physical AI Chatbot API",
    description="RAG-powered chatbot for Physical AI & Humanoid Robotics textbook",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models for API
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    sources: List[dict]
    session_id: str
    response_time_ms: int
    sources_count: int
    error: Optional[str] = None


class ChatHistory(BaseModel):
    messages: List[dict]
    session_id: str


class SessionStats(BaseModel):
    total_sessions: int
    total_messages: int
    avg_messages_per_session: float
    top_sessions: List[dict]


# Helper function to generate session ID
def get_or_create_session_id(provided_id: Optional[str]) -> str:
    """Generate or validate session ID"""
    if provided_id:
        # Validate format (basic validation)
        if len(provided_id) >= 4:
            return provided_id
    # Generate new session ID
    return str(uuid.uuid4())


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(message: ChatMessage):
    """
    Main chat endpoint

    Args:
        message: User message and optional session ID

    Returns:
        ChatResponse: AI response with sources
    """
    session_id = get_or_create_session_id(message.session_id)

    try:
        result = run_chat(session_id, message.message)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )


@app.get("/chat/session/{session_id}/history", response_model=ChatHistory)
async def get_chat_history_endpoint(session_id: str, limit: int = 50):
    """
    Get chat history for a session

    Args:
        session_id: Session identifier
        limit: Maximum number of messages to return

    Returns:
        ChatHistory: List of messages in the session
    """
    try:
        history = get_chat_history(session_id, limit)
        return ChatHistory(messages=history, session_id=session_id)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve chat history: {str(e)}"
        )


@app.get("/chat/stats", response_model=SessionStats)
async def get_chat_stats_endpoint():
    """
    Get chat system statistics

    Returns:
        SessionStats: Usage statistics
    """
    try:
        stats = get_session_stats()
        return stats
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get stats: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Physical AI Chatbot v2.0",
        "timestamp": "2025-12-09"
    }


@app.get("/")
async def root():
    """Root endpoint with service information"""
    return {
        "service": "Physical AI Chatbot API",
        "version": "2.0.0",
        "status": "running",
        "endpoints": {
            "chat": "/chat",
            "history": "/chat/session/{session_id}/history",
            "stats": "/chat/stats",
            "health": "/health"
        }
    }


# Example usage for development
if __name__ == "__main__":
    import uvicorn

    print("🚀 Starting Physical AI Chatbot API Server")
    print("API Documentation: http://localhost:8000/docs")
    print("Health Check: http://localhost:8000/health")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )