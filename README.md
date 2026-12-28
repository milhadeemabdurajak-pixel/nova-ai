# NOVA AI

**An independent, modular AI agent system focused on memory, tools, model integration, and autonomous development.**

NOVA is an open-source project to build an AI system that you can understand, extend, and run yourself. The goal is not just another chatbot UI: NOVA is designed around a small agent core, replaceable model providers, persistent memory, and permission-aware tools.

> **Status:** Early development. This repository is a working foundation, not a finished autonomous assistant. Tool execution is intentionally conservative: the starter version does not run arbitrary shell commands or modify files on its own.

## Project goals

- **Independent architecture:** NOVA owns its agent loop, memory format, and tool interfaces.
- **Model flexibility:** begin with a local Ollama model; add other providers through adapters.
- **Useful memory:** save and retrieve explicit notes locally in a transparent JSON file.
- **Extensible tools:** add capabilities behind clear schemas and approval boundaries.
- **Reproducible development:** tests, documentation, and small modules instead of one giant script.
- **Accessible ecosystem:** keep the core lightweight and make contributions understandable.

## Current foundation

- Python package and command-line entry point
- Local Ollama chat adapter
- JSON-based local memory store
- Minimal agent orchestration loop
- Configuration through environment variables
- Unit tests for memory behavior

## Quick start

### 1. Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running locally
- A model downloaded in Ollama, for example `qwen2.5:3b`

### 2. Install

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:
```bash
source .venv/bin/activate
```

Then:
```bash
python -m pip install -e .
```

### 3. Run

Make sure Ollama is running, then:
```bash
ollama pull qwen2.5:3b
nova
```

You can override the model or endpoint:
```powershell
$env:NOVA_MODEL="qwen2.5:3b"
$env:NOVA_OLLAMA_URL="http://localhost:11434"
nova
```

Or run the package without installing the command:
```bash
python -m nova
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `NOVA_MODEL` | `qwen2.5:3b` | Ollama model name |
| `NOVA_OLLAMA_URL` | `http://localhost:11434` | Local Ollama server |
| `NOVA_MEMORY_PATH` | `~/.nova/memory.json` | Local memory file |

NOVA stores memory on your device. Do not put passwords, API keys, private credentials, or sensitive personal information in memory.

## Architecture

```text
User
 |
 v
CLI / future interfaces
 |
 v
Agent Orchestrator ----> Model Provider (Ollama today)
 |
 +---------------------> Memory Store (local JSON)
 |
 +---------------------> Tool Registry (future, permission-gated)
```

See [docs/architecture.md](docs/architecture.md) for design details and [ROADMAP.md](ROADMAP.md) for planned work.

## Contributing

Contributions are welcome. Start with a focused issue or a small pull request. Please include tests for behavior changes and update documentation when public interfaces change.

Good first contribution areas:
- provider adapters
- memory search and organization
- safer tool permission interfaces
- test coverage
- documentation and setup improvements

## Safety and privacy principles

- Local-first defaults where practical.
- No hidden collection or transmission of memory.
- No arbitrary command execution in the starter agent.
- Tools should declare what they do and request approval before consequential actions.
- Model output is untrusted input; validate it before passing it to tools.

## License

No license has been selected yet. Until a license is added, standard copyright applies and reuse permissions are not automatically granted.
