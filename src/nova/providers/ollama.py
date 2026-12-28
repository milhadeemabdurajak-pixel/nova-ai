"""Minimal adapter for a locally running Ollama server."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class OllamaProvider:
    def __init__(self, base_url: str, model: str, timeout: int = 120) -> None:
        self.endpoint = f"{base_url.rstrip('/')}/api/chat"
        self.model = model
        self.timeout = timeout

    def chat(self, messages: list[dict[str, str]]) -> str:
        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "stream": False,
        }).encode("utf-8")
        request = Request(
            self.endpoint,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=self.timeout) as response:
                result = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Ollama returned HTTP {exc.code}: {detail}") from exc
        except URLError as exc:
            raise RuntimeError(
                "Could not reach Ollama. Start Ollama and check NOVA_OLLAMA_URL."
            ) from exc
        except TimeoutError as exc:
            raise RuntimeError("The Ollama request timed out.") from exc

        message = result.get("message", {})
        content = message.get("content")
        if not isinstance(content, str):
            raise RuntimeError("Ollama returned an unexpected response.")
        return content.strip()
