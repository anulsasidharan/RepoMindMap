# System Architecture

## Frontend

- **Framework**: Next.js 14 (App Router) + TypeScript
- **Graph Visualization**: Cytoscape.js with `cytoscape-fcose` clustered layout plugin
  - Alternative/fallback: React Flow, D3.js force simulation, Sigma.js
- **File Tree Panel**: Custom recursive React component (VS Code Explorer style)
- **Styling**: Tailwind CSS + shadcn/ui
- **State Management**: Zustand (graph data, selection state, filter state)
- **Search**: Fuse.js for fuzzy symbol search

## Backend

- **Framework**: FastAPI (Python)
  - Alternative: Node.js NestJS
- **Repository Parsing**: `tree-sitter` (universal, multi-language, handles malformed code)
  - Python also: `ast`, `libcst`
  - JS/TS also: Babel parser, TypeScript Compiler API
- **Graph Construction**: `networkx` (Python) — in-memory graph operations
- **GitHub Integration**: PyGithub or GitHub REST API
- **Caching**: Redis (parsed graphs per repo + commit SHA)
- **Job Queue**: Celery (async parsing for large repos)

## Graph Database

- **Primary Recommendation**: Neo4j (native graph DB, Cypher query language)
- **Alternatives**:
  - PostgreSQL + graph extension tables (simpler ops)
  - ArangoDB (multi-model)

## Search & Indexing

- **Primary**: OpenSearch or Elasticsearch
- **Use cases**: symbol search, semantic code search, repository indexing

## Infrastructure

- **Containerization**: Docker + Docker Compose
- **Relational DB**: PostgreSQL (repo metadata, user sessions, cached snapshots)
- **Storage**: S3-compatible (exported HTML/PNG/JSON artifacts)
- **Optional**: Kubernetes manifests + Terraform IaC for cloud deployment

## Directory Structure

```
repomindmap/
├── CLAUDE.md
├── docker-compose.yml
├── backend/
│   ├── app/
│   │   ├── main.py                     # FastAPI app entry
│   │   ├── api/
│   │   │   ├── repos.py                # Repo parsing endpoints
│   │   │   ├── nodes.py                # Node/connectivity endpoints
│   │   │   ├── analysis.py             # Circular deps, dead code, hotspots
│   │   │   └── export.py               # Export endpoints
│   │   ├── parsers/
│   │   │   ├── base.py                 # Abstract BaseParser interface
│   │   │   ├── python_parser.py        # ast + libcst + tree-sitter
│   │   │   ├── js_parser.py            # Babel + tree-sitter
│   │   │   └── ts_parser.py            # TS Compiler API + tree-sitter
│   │   ├── graph/
│   │   │   ├── builder.py              # Construct networkx graph from AST data
│   │   │   ├── analyzer.py             # Ego graph, ancestors, descendants
│   │   │   └── serializer.py           # Graph → JSON for frontend
│   │   ├── ingestion/
│   │   │   ├── github.py               # GitHub API / git clone
│   │   │   └── local.py                # ZIP / local path handler
│   │   ├── models/
│   │   │   └── schema.py               # Pydantic models (GraphNode, GraphEdge, RepoGraph)
│   │   ├── db/
│   │   │   ├── postgres.py             # SQLAlchemy models
│   │   │   └── neo4j_client.py         # Neo4j graph persistence (Phase 4)
│   │   └── tasks/
│   │       └── parse_tasks.py          # Celery async tasks
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app/
│   │   ├── page.tsx                    # Landing / repo input
│   │   ├── map/[repoId]/
│   │   │   └── page.tsx                # Main mind map view
│   │   └── layout.tsx
│   ├── components/
│   │   ├── FileExplorer/
│   │   │   ├── FileTree.tsx            # Left panel recursive tree
│   │   │   ├── TreeNode.tsx            # Individual node row with icon + badge
│   │   │   └── SearchBar.tsx           # Fuse.js symbol search
│   │   ├── MindMap/
│   │   │   ├── GraphCanvas.tsx         # Cytoscape.js wrapper
│   │   │   ├── NodeTooltip.tsx         # Hover metadata tooltip
│   │   │   ├── FilterBar.tsx           # Edge type checkboxes
│   │   │   ├── ModeSelector.tsx        # View mode switcher
│   │   │   └── MiniMap.tsx             # Overview navigator
│   │   └── ui/                         # shadcn/ui components
│   ├── store/
│   │   ├── graphStore.ts               # Zustand: graph data, selection, Focus Mode
│   │   └── filterStore.ts              # Zustand: active edge filters, visible types
│   ├── lib/
│   │   ├── api.ts                      # API client (fetch wrappers)
│   │   └── cytoscapeUtils.ts           # Layout configs, style definitions
│   ├── package.json
│   └── Dockerfile
└── infra/
    ├── terraform/                      # Optional: AWS/GCP IaC
    └── k8s/                            # Optional: Kubernetes manifests
```
