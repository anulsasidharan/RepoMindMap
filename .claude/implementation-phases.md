# Implementation Phases

Implement phases sequentially. Do not start Phase N+1 until Phase N tasks are complete and tested against real repositories.

Each new feature added in any phase requires all four layers:
1. API endpoint (FastAPI)
2. Pydantic schema (`backend/app/models/schema.py`)
3. Frontend component (`frontend/components/`)
4. Zustand state slice (`frontend/store/`)

---

## Phase 1 — Core MVP (Weeks 1–3)

- [ ] FastAPI backend scaffolding + Docker Compose
- [ ] Python + JavaScript/TypeScript parser using `tree-sitter`
- [ ] GitHub URL ingestion (public repos)
- [ ] Basic graph construction with `networkx`
- [ ] PostgreSQL schema for repo metadata
- [ ] Next.js frontend with Cytoscape.js force layout
- [ ] Left panel file tree (static display)
- [ ] Render nodes + edges on canvas
- [ ] Basic hover tooltips

**Phase 1 definition of done**: Parse a public Python or TypeScript GitHub repo and render an interactive node graph in the browser.

---

## Phase 2 — Focus Mode (Weeks 4–5)

- [ ] Node selection in left panel → triggers Focus Mode
- [ ] Dim/highlight connected subgraph (Cytoscape class-based)
- [ ] Depth selector (1-hop / 2-hop / full chain)
- [ ] "Show All" / "Isolate" / "Restore" toggles
- [ ] Multi-select (Ctrl+click) overlay
- [ ] Edge type filter checkboxes (top bar)
- [ ] Visualization mode switcher

**Phase 2 definition of done**: Click any node and see its connectivity highlighted within 200ms; edge filter toggles apply without re-fetch.

---

## Phase 3 — Completeness & Polish (Weeks 6–7)

- [ ] Redis caching of parsed graphs (keyed by repo + commit SHA)
- [ ] Celery async parsing for large repos (>500 files)
- [ ] SSE streaming for progressive graph rendering
- [ ] Fuzzy search across all symbols (Fuse.js)
- [ ] ZIP upload support
- [ ] Export: PNG / SVG / HTML / JSON
- [ ] Dark/light theme
- [ ] Mini-map navigator

**Phase 3 definition of done**: A 500-file TypeScript monorepo parses in < 30s async; graph streams progressively to the browser; export to HTML produces a shareable self-contained file.

---

## Phase 4 — Advanced Analysis (Weeks 8–10)

- [ ] Neo4j integration for persistent graph storage
- [ ] OpenSearch symbol indexing
- [ ] Circular dependency detection + highlight
- [ ] Dead code detection (nodes with 0 incoming edges)
- [ ] Hotspot analysis (most-connected nodes)
- [ ] Language support expansion: Java, Go, C#, Kotlin, Rust
- [ ] Private repo support (GitHub OAuth)
- [ ] Diff mode: compare two commits' graphs side-by-side

---

## Phase 5 — AI & Enterprise (Weeks 11+)

- [ ] Claude / OpenAI LLM integration for module/function explanation
- [ ] Auto-generated onboarding documentation
- [ ] GitHub/GitLab/Bitbucket OAuth + live repo sync
- [ ] PR impact analysis (diff → affected graph nodes)
- [ ] CI/CD integration (report dependency changes per PR)
- [ ] Architecture drift detection
- [ ] Team ownership mapping

**LLM integration note**: Use `ANTHROPIC_API_KEY` for Claude (primary). Make LLM provider pluggable — OpenAI GPT-4o, Google Gemini, and Ollama (local) should be swappable via config. See environment variables in `.claude/environment.md`.
