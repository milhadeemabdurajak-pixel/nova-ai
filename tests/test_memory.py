import json

import pytest

from nova.memory import MemoryStore


def test_add_and_list_note(tmp_path):
    store = MemoryStore(str(tmp_path / "memory.json"))
    note = store.add("Prefers concise explanations")

    assert note["text"] == "Prefers concise explanations"
    assert store.list_notes()[0]["id"] == note["id"]


def test_forget_note(tmp_path):
    store = MemoryStore(str(tmp_path / "memory.json"))
    note = store.add("Temporary note")

    assert store.forget(note["id"]) is True
    assert store.list_notes() == []
    assert store.forget(note["id"]) is False


def test_reject_empty_note(tmp_path):
    store = MemoryStore(str(tmp_path / "memory.json"))
    with pytest.raises(ValueError):
        store.add("   ")


def test_invalid_json_is_reported(tmp_path):
    path = tmp_path / "memory.json"
    path.write_text("{broken", encoding="utf-8")
    store = MemoryStore(str(path))

    with pytest.raises(RuntimeError):
        store.list_notes()
