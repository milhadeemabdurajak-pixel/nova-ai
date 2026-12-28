"""Environment-based configuration for NOVA."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    model: str = "qwen2.5:3b"
    ollama_url: str = "http://localhost:11434"
    memory_path: str = "~/.nova/memory.json"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            model=os.getenv("NOVA_MODEL", "qwen2.5:3b"),
            ollama_url=os.getenv("NOVA_OLLAMA_URL", "http://localhost:11434").rstrip("/"),
            memory_path=os.getenv("NOVA_MEMORY_PATH", "~/.nova/memory.json"),
        )
