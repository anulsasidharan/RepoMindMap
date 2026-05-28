# Performance & Scalability

## Performance Benchmarks (Success Criteria)

| Operation                                        | Target          |
|--------------------------------------------------|-----------------|
| Parse a 50-file Python repo                      | < 5 seconds     |
| Parse a 500-file TypeScript monorepo (async)     | < 30 seconds    |
| Mind map renders and becomes interactive         | < 2 seconds     |
| Focus Mode activates on any node selection       | < 200ms         |
| Edge visibility filter toggle                    | < 200ms (zero re-fetch) |

## Scalability Requirements

The platform must handle:
- Large enterprise monorepos (100k+ files)
- Multi-language repositories
- Microservice architectures (many small repos linked)
- Repositories with deep nesting and circular dependencies

## Backend Constraints

| Threshold       | Strategy                                                    |
|-----------------|-------------------------------------------------------------|
| > 500 files     | Use Celery async parse; client polls `/repos/{id}` for status |
| > 5000 nodes    | Enable `cytoscape-fcose` clustered layout; disable animations |
| Large graphs    | Stream via SSE — don't send full graph JSON in one response  |

## Frontend Rendering Strategies

- **Lazy-load deep branches**: don't render full graph on initial load for large repos — expand on demand
- **Graph chunking**: send subgraphs from backend, merge into Zustand store progressively
- **Virtualized rendering**: for 10k+ node graphs, only render visible viewport nodes
- **Filter toggles are client-side**: never re-fetch on filter change — apply via Cytoscape class toggling
- **`cytoscape-fcose` threshold**: switch from force layout to clustered layout at > 5000 nodes

## Caching Strategy

Redis cache key: `graph:{repoId}:{commitSha}`

- Cache full serialized graph JSON after first parse
- TTL: 24 hours (configurable)
- Invalidate when a new commit SHA is detected
- For repos > 500 files, also cache ego-graph subgraphs per `nodeId` for Focus Mode queries
- Cache keys for analysis endpoints: `analysis:circular:{repoId}`, `analysis:dead:{repoId}`, `analysis:hotspots:{repoId}`

## Background Indexing

- All parse jobs for repos > 50 files go through Celery
- Celery worker reports progress via Redis pub/sub → SSE → frontend progress bar
- Parse jobs are idempotent: same `{repoUrl, commitSha}` returns cached result without re-parsing

## Inspiration Reference

These tools informed the approach:
- VS Code Explorer (left panel UX)
- Sourcegraph (code intelligence and search)
- Neo4j Bloom (graph visualization)
- CodeSee (automated code maps)
- dependency-cruiser (dependency analysis)
- GraphXR (3D graph exploration)
- Obsidian (mind map / linked notes)
