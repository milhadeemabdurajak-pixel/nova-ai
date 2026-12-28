"""Command-line interface for NOVA."""

import argparse

from nova.agent import Agent
from nova.config import Settings
from nova.memory import MemoryStore
from nova.providers.ollama import OllamaProvider


def build_agent() -> tuple[Agent, MemoryStore]:
    settings = Settings.from_env()
    memory = MemoryStore(settings.memory_path)
    provider = OllamaProvider(settings.ollama_url, settings.model)
    return Agent(provider, memory), memory


def main() -> None:
    parser = argparse.ArgumentParser(prog="nova", description="NOVA local AI assistant")
    parser.add_argument("--version", action="version", version="NOVA 0.1.0")
    args = parser.parse_args()

    agent, memory = build_agent()
    print("NOVA is ready. Type /help for commands, /exit to quit.")
    while True:
        try:
            message = input("\nYou > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nNOVA session ended.")
            break
        if not message:
            continue
        if message in {"/exit", "/quit"}:
            print("NOVA session ended.")
            break
        if message == "/help":
            print("Commands: /help, /memory, /remember <note>, /forget <id>, /exit")
            continue
        if message == "/memory":
            notes = memory.list_notes()
            if not notes:
                print("No saved notes.")
            for note in notes:
                print(f"{note.get('id')}  {note.get('text')}")
            continue
        if message.startswith("/remember "):
            try:
                note = memory.add(message[len("/remember "):])
                print(f"Saved note {note['id']}.")
            except ValueError as exc:
                print(exc)
            continue
        if message.startswith("/forget "):
            note_id = message[len("/forget "):].strip()
            print("Note deleted." if memory.forget(note_id) else "No note found with that ID.")
            continue
        try:
            print("\nNOVA > " + agent.respond(message))
        except RuntimeError as exc:
            print(f"\nNOVA error: {exc}")


if __name__ == "__main__":
    main()
