"""Small, transparent local JSON memory store."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from uuid import uuid4


class MemoryStore:
    def __init__(self, path: str) -> None:
        self.path = Path(path).expanduser()

    def _read(self) -> list[dict[str, str]]:
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Could not read NOVA memory at {self.path}: {exc}") from exc
        if not isinstance(data, list):
            raise RuntimeError("NOVA memory file must contain a JSON list.")
        return [item for item in data if isinstance(item, dict)]

    def list_notes(self) -> list[dict[str, str]]:
        return self._read()

    def add(self, text: str) -> dict[str, str]:
        clean = text.strip()
        if not clean:
            raise ValueError("Memory note cannot be empty.")
        notes = self._read()
        note = {
            "id": uuid4().hex[:12],
            "text": clean,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        notes.append(note)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(notes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return note

    def forget(self, note_id: str) -> bool:
        notes = self._read()
        remaining = [note for note in notes if note.get("id") != note_id]
        if len(remaining) == len(notes):
            return False
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(remaining, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return True
