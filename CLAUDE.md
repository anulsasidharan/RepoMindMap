# CLAUDE.md — RepoMindMap

> **"Google Maps for Codebases"** — An AI-powered repository visualization platform that converts source code into an interactive, explorable mind map of code connectivity.

---

## Project Vision

Build a platform that helps developers:
- understand large repositories quickly
- visualize code relationships at any level of granularity
- inspect function-level dependencies
- analyze application-wide impact of any change
- navigate repositories visually instead of manually searching code

Modern repositories are difficult to understand because codebases are massive, dependencies are hidden, and architectural documentation becomes outdated. This platform generates a **living, interactive code connectivity map** directly from the repository source — no manual documentation required.

---

## Development Rules

- Implement phases sequentially — never start Phase N+1 before Phase N is complete
- Every new feature requires all four layers: **API endpoint + Pydantic schema + frontend component + Zustand state slice**
- Add new node/edge types to the data model **before** implementing parser support
- Use AST-based parsing (tree-sitter) — **never regex**
- Filter toggles on the frontend must be client-side (< 200ms, zero re-fetch)

---

## Detailed Specifications

@.claude/architecture.md

@.claude/data-models.md

@.claude/api-reference.md

@.claude/parsers.md

@.claude/graph-engine.md

@.claude/ui-components.md

@.claude/implementation-phases.md

@.claude/environment.md

@.claude/performance.md

---

## Custom Commands

| Command            | Description                                              |
|--------------------|----------------------------------------------------------|
| `/check-phase`     | Audit current phase progress against actual codebase     |
| `/new-parser`      | Scaffold a new language parser end-to-end                |
| `/new-feature`     | Implement a feature across all four required layers      |
| `/graph-debug`     | Debug connectivity issues for a specific graph node      |
