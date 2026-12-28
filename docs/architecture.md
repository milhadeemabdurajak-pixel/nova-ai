# NOVA Architecture

## Overview

NOVA is organized around four boundaries:

1. **Agent:** coordinates a user message, model call, and memory context.
2. **Provider:** adapts a model API to a small common interface.
3. **Memory:** stores explicit user-approved notes locally.
4. **Tools (planned):** expose capabilities through declared schemas and permission checks.

The boundaries are intentionally small so that one part can be replaced without rewriting the whole application.

## Request flow

1. The CLI receives a message.
2. The agent loads a small set of saved notes.
3. The provider receives the system prompt, memory context, and user message.
4. The provider returns text.
5. The CLI displays the answer.

The current version does not autonomously call tools. This is deliberate: tool execution will be introduced only after the permission and validation interfaces are in place.

## Provider contract

A provider implements:

```python
class ModelProvider:
    def chat(self, messages: list[dict[str, str]]) -> str:
        ...
```

The first implementation uses Ollama's local `/api/chat` endpoint.

## Memory

The starter memory store is a JSON list at `~/.nova/memory.json`. Each item has an ID, text, and creation timestamp. It is intentionally simple and inspectable.

Memory is not a transcript archive. Add only notes that are useful and appropriate to retain. Users can remove notes with the `forget` command or delete the local file.

## Future tool boundary

A future tool should declare:
- a stable name and description
- an input schema
- whether it reads or changes external state
- the permissions it needs
- validation and timeout behavior

Tools that modify files, publish content, send messages, or affect external services should require explicit approval. Model-generated arguments must be validated as untrusted input.

## Privacy

- Memory remains local by default.
- The model endpoint is configurable.
- A local model is recommended for the initial setup.
- Never commit local memory, credentials, tokens, or private configuration.
