import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv
from typing import List, Dict

# ── Load environment variables ──────────────────────────────
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=GROQ_API_KEY)

# ── Create FastAPI app ───────────────────────────────────────
app = FastAPI(
    title="AI Chatbot API",
    description="A REST API backend for an AI chatbot powered by Groq LLaMA 3.3 70B",
    version="1.0.0"
)

# ── In-memory chat history (resets when server restarts) ────
chat_history: List[Dict[str, str]] = []

# ── Request/Response Models (Pydantic) ───────────────────────
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

class HistoryResponse(BaseModel):
    history: List[Dict[str, str]]

# ── Routes ────────────────────────────────────────────────────

@app.get("/")
def root():
    """Root endpoint — just confirms the API is alive"""
    return {"message": "AI Chatbot API is running. Visit /docs for full documentation."}


@app.get("/health")
def health_check():
    """Health check endpoint — used to verify server status"""
    return {"status": "ok", "service": "AI Chatbot API"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Send a message to the AI chatbot and get a reply.
    Maintains conversation history for context.
    """
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # Add user message to history
    chat_history.append({"role": "user", "content": request.message})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=chat_history[-10:],  # last 10 messages for context
            max_tokens=1024,
            temperature=0.7
        )
        reply = response.choices[0].message.content

        # Add AI reply to history
        chat_history.append({"role": "assistant", "content": reply})

        return ChatResponse(reply=reply)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI service error: {str(e)}")


@app.get("/history", response_model=HistoryResponse)
def get_history():
    """Returns the full conversation history"""
    return HistoryResponse(history=chat_history)


@app.delete("/history")
def clear_history():
    """Clears the conversation history"""
    chat_history.clear()
    return {"message": "Chat history cleared successfully"}


# ── Run with: uvicorn main:app --reload ──────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)