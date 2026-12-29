from pathlib import Path
from uuid import uuid4
from fastapi import FastAPI,HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,Field
from crystal.reasoning.engine import CrystalEngine
from nyxcore.config import settings
from nyxcore.memory.store import ConversationStore
BASE_DIR=Path(__file__).resolve().parent
app=FastAPI(title=settings.app_name,version="27.0.0",description="NYXCORE N27 powered by CRYSTAL C27")
app.mount("/static",StaticFiles(directory=BASE_DIR/"static"),name="static")
store=ConversationStore(settings.data_dir/"conversations.json",settings.max_history)
engine=CrystalEngine()
class ChatRequest(BaseModel):
    message:str=Field(min_length=1,max_length=4000)
    conversation_id:str|None=Field(default=None,max_length=80)
class ChatResponse(BaseModel):
    reply:str
    conversation_id:str
    app_version:str="N27"
    engine_version:str="C27"
@app.get("/",response_class=HTMLResponse)
def home(): return (BASE_DIR/"static"/"index.html").read_text(encoding="utf-8")
@app.get("/api/health")
def health(): return {"status":"ok","application":"NYXCORE N27","engine":"CRYSTAL C27","model_connected":engine.provider.enabled}
@app.post("/api/chat",response_model=ChatResponse)
def chat(request:ChatRequest):
    cid=request.conversation_id or str(uuid4()); history=store.get(cid)
    try: reply=engine.respond(request.message,history)
    except Exception as exc: raise HTTPException(status_code=500,detail="The intelligence engine encountered an error.") from exc
    store.append(cid,"user",request.message); store.append(cid,"assistant",reply)
    return ChatResponse(reply=reply,conversation_id=cid)
@app.delete("/api/conversations/{conversation_id}")
def clear_conversation(conversation_id:str):
    store.clear(conversation_id); return {"status":"cleared","conversation_id":conversation_id}
