"""Adapters for local Ollama and OpenAI-compatible language-model servers."""

from dataclasses import dataclass

import httpx

from nyxcore.config import settings


@dataclass
class ProviderResult:
    text: str
    provider: str
    model: str


class ModelUnavailable(RuntimeError):
    """Raised when the configured language model cannot answer."""


class ModelProvider:
    @property
    def configured(self) -> bool:
        if settings.provider == "ollama":
            return bool(settings.model_base_url and settings.model_name)
        if settings.provider == "openai-compatible":
            return bool(settings.model_base_url and settings.model_name)
        return False

    def describe(self) -> dict[str, str | bool]:
        return {
            "provider": settings.provider,
            "model": settings.model_name or "not configured",
            "configured": self.configured,
            "api_key_required": settings.provider == "openai-compatible",
        }

    def complete(self, system_prompt: str, history: list[dict[str, str]], message: str) -> ProviderResult:
        if not self.configured:
            raise ModelUnavailable("No supported model provider is configured.")

        messages = [{"role": "system", "content": system_prompt}]
        for item in history[-24:]:
            role, content = item.get("role"), item.get("content")
            if role in {"user", "assistant"} and isinstance(content, str):
                messages.append({"role": role, "content": content})
        messages.append({"role": "user", "content": message})

        try:
            if settings.provider == "ollama":
                response = httpx.post(
                    settings.model_base_url + "/api/chat",
                    json={
                        "model": settings.model_name,
                        "messages": messages,
                        "stream": False,
                        "options": {"temperature": settings.temperature, "num_predict": settings.max_tokens},
                    },
                    timeout=settings.request_timeout,
                )
                response.raise_for_status()
                text = response.json()["message"]["content"].strip()
            else:
                headers = {"Content-Type": "application/json"}
                if settings.model_api_key:
                    headers["Authorization"] = f"Bearer {settings.model_api_key}"
                response = httpx.post(
                    settings.model_base_url + "/chat/completions",
                    headers=headers,
                    json={
                        "model": settings.model_name,
                        "messages": messages,
                        "temperature": settings.temperature,
                        "max_tokens": settings.max_tokens,
                    },
                    timeout=settings.request_timeout,
                )
                response.raise_for_status()
                text = response.json()["choices"][0]["message"]["content"].strip()

            if not text:
                raise ModelUnavailable("The configured model returned an empty response.")
            return ProviderResult(text=text, provider=settings.provider, model=settings.model_name)
        except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError) as exc:
            raise ModelUnavailable(
                "I couldn't reach the configured model. Check that the model server is running, "
                "the model is installed, and the provider settings are correct."
            ) from exc
