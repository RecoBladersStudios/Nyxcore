import httpx
from nyxcore.config import settings
class ModelProvider:
    @property
    def enabled(self)->bool: return bool(settings.model_base_url and settings.model_api_key and settings.model_name)
    def complete(self,system_prompt:str,history:list[dict[str,str]],message:str)->str:
        headers={"Authorization":f"Bearer {settings.model_api_key}","Content-Type":"application/json"}
        messages=[{"role":"system","content":system_prompt}]
        messages.extend({"role":x["role"],"content":x["content"]} for x in history[-12:] if x.get("role") in {"user","assistant"})
        messages.append({"role":"user","content":message})
        payload={"model":settings.model_name,"messages":messages,"temperature":settings.temperature,"max_tokens":settings.max_tokens}
        try:
            response=httpx.post(settings.model_base_url+"/chat/completions",headers=headers,json=payload,timeout=60); response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"].strip()
        except (httpx.HTTPError,KeyError,IndexError,TypeError,ValueError): return "I couldn't reach the configured AI provider. Check its URL, model name, API key, and server logs."
