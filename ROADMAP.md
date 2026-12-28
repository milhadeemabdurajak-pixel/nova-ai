# NOVA Roadmap

This roadmap is directional. Priorities may change as the project is tested and contributors get involved.

## Phase 1 — Reliable foundation
- [x] Establish the Python package structure.
- [x] Add a local Ollama provider.
- [x] Add transparent local JSON memory.
- [x] Add a minimal CLI and tests.
- [ ] Add continuous integration on supported Python versions.
- [ ] Improve error messages and setup documentation.

## Phase 2 — Agent capabilities
- [ ] Add a typed tool interface and registry.
- [ ] Add explicit user approval for tools that change files or external state.
- [ ] Add conversation sessions and context management.
- [ ] Add structured logging with private data redaction.
- [ ] Add provider capability checks and timeouts.

## Phase 3 — Memory and integrations
- [ ] Add searchable memory with tags and timestamps.
- [ ] Add import/export and user-controlled memory deletion.
- [ ] Add optional SQLite storage.
- [ ] Add more provider adapters behind the same interface.
- [ ] Add a simple local API for other interfaces.

## Phase 4 — Creator and development workflows
- [ ] Explore a Roblox development tool adapter with read-only mode first.
- [ ] Add project planning and code-review workflows.
- [ ] Add recording and content workflow integrations only with clear user consent.
- [ ] Add sandboxed execution for carefully scoped development tasks.

## Principles
- Keep the core understandable and modular.
- Prefer local and low-cost options.
- Make permissions visible and revocable.
- Test before adding complexity.
- Never treat model-generated text as trusted instructions.
