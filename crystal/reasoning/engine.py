import re
from crystal.calculations.calculator import calculate
from crystal.models.provider import ModelProvider
SYSTEM_PROMPT="You are CRYSTAL C27, the intelligence engine powering NYXCORE N27. Be accurate, clear, and honest about uncertainty. Never claim actions you have not performed."
class CrystalEngine:
    def __init__(self,provider=None): self.provider=provider or ModelProvider()
    def respond(self,message:str,history:list[dict[str,str]])->str:
        text=message.strip()
        if not text: return "Send me a message and I'll do my best to help."
        if self._looks_like_calculation(text):
            try: return f"The result is **{calculate(self._extract_expression(text))}**."
            except ValueError: pass
        if self.provider.enabled: return self.provider.complete(SYSTEM_PROMPT,history,text)
        return self._demo_response(text)
    @staticmethod
    def _looks_like_calculation(text:str)->bool:
        candidate=re.sub(r"^(what is|calculate|compute)\s+","",text.lower()).rstrip("?")
        return bool(re.fullmatch(r"[\d\s.+*/()%\-^a-z]+",candidate)) and any(c.isdigit() for c in candidate) and any(op in candidate for op in "+*/%-^")
    @staticmethod
    def _extract_expression(text:str)->str: return re.sub(r"^(what is|calculate|compute)\s+","",text.strip(),flags=re.I).rstrip(" ?").replace("^","**")
    @staticmethod
    def _demo_response(text:str)->str:
        lower=text.lower()
        if any(w in lower for w in ("hello","hi","hey")): return "Hey! I'm **NYXCORE N27**, powered by **CRYSTAL C27**. I'm in local demo mode. Try a calculation or connect a model provider."
        if "who are you" in lower or "what are you" in lower: return "I'm **CRYSTAL C27**, the intelligence engine behind NYXCORE N27. This build includes local conversation handling and calculation tools. Connect a language model for broader AI responses."
        return "I'm currently in **local demo mode**, so I don't have a full language model connected. I received your message: “"+text[:400]+"”. Configure a provider to enable broader AI responses."
