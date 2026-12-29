"""NYXCORE N27 web application and API."""

from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from crystal.reasoning.engine import CrystalEngine
from nyxcore.config import settings
from nyxcore.memory.store import ConversationStore

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title=settings.app_name, version="27.0.0",
              description="NYXCORE N27 powered by CRYSTAL C27")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
store = ConversationStore(settings.data_dir / "conversations.json", settings.max_history)
engine = CrystalEngine()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    conversation_id: str | None = Field(default=None, min_length=1, max_length=80)


class ChatResponse(BaseModel):
    reply: str
    conversation_id: str
    app_version: str = "N27"
    engine_version: str = "C27"


@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "static" / "index.html").read_text(encoding="utf-8")


@app.get("/api/health")
def health():
    return {"status": "ok", "application": settings.app_name,
            "engine": settings.engine_name, "model": engine.provider.describe(),
            "live_web_search": True}


@app.get("/api/capabilities")
def capabilities():
    return {
        "application": "NYXCORE N27",
        "intelligence_engine": "CRYSTAL C27",
        "features": ["browser chat", "general language-model conversations",
                     "conversation history", "safe arithmetic", "live web search",
                     "K-pop and Korean entertainment search", "Miraculous search",
                     "Pokémon Horizons search"],
        "tools": {"calculator": True, "web_search": True,
                  "file_access": False, "code_execution": False},
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    conversation_id = request.conversation_id or str(uuid4())
    history = store.get(conversation_id)
    try:
        reply = engine.respond(request.message, history)
    except Exception as exc:
        raise HTTPException(status_code=500, detail="The intelligence engine encountered an error.") from exc
    store.append(conversation_id, "user", request.message)
    store.append(conversation_id, "assistant", reply)
    return ChatResponse(reply=reply, conversation_id=conversation_id)


@app.delete("/api/conversations/{conversation_id}")
def clear_conversation(conversation_id: str):
    store.clear(conversation_id)
    return {"status": "cleared", "conversation_id": conversation_id}
