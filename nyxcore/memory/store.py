import json
from pathlib import Path
from threading import Lock
from typing import Any
class ConversationStore:
    def __init__(self,path:Path,max_history:int=20):
        self.path=path; self.max_history=max(2,max_history); self._lock=Lock(); self.path.parent.mkdir(parents=True,exist_ok=True)
    def _load(self)->dict[str,list[dict[str,str]]]:
        if not self.path.exists(): return {}
        try:
            data:Any=json.loads(self.path.read_text(encoding="utf-8")); return data if isinstance(data,dict) else {}
        except (json.JSONDecodeError,OSError): return {}
    def get(self,conversation_id:str)->list[dict[str,str]]:
        with self._lock: return list(self._load().get(conversation_id,[]))
    def append(self,conversation_id:str,role:str,content:str)->None:
        if role not in {"user","assistant"}: raise ValueError("Unsupported message role")
        with self._lock:
            data=self._load(); history=data.setdefault(conversation_id,[]); history.append({"role":role,"content":content}); data[conversation_id]=history[-self.max_history:]
            self.path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    def clear(self,conversation_id:str)->None:
        with self._lock:
            data=self._load(); data.pop(conversation_id,None); self.path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
