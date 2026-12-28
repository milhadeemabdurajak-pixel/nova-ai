"""Programmatic NOVA example. Requires Ollama to be running."""

from nova.config import Settings
from nova.memory import MemoryStore
from nova.providers.ollama import OllamaProvider
from nova.agent import Agent

settings = Settings.from_env()
nova = Agent(
    provider=OllamaProvider(settings.ollama_url, settings.model),
    memory=MemoryStore(settings.memory_path),
)

print(nova.respond("Explain what a modular AI agent architecture is in simple terms."))
