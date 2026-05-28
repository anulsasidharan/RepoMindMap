# API Reference

Base URL: `http://localhost:8000` (dev) / configured via `NEXT_PUBLIC_API_URL`

All endpoints return JSON. Errors follow `{ detail: string }` (FastAPI default).

---

## Repository Parsing

```
POST   /api/repos/parse
```
Submit a repo for parsing. Body: `{ repoUrl?: string, zipFile?: File, localPath?: string }`
Returns: `{ repoId: string, status: "queued" | "parsing" | "done" | "error" }`

```
GET    /api/repos/{repoId}
```
Poll parse status and get repo metadata. Returns `RepoGraph` stats once done.

```
GET    /api/repos/{repoId}/graph
```
Full graph JSON (`RepoGraph`). Only call after status is `"done"`. For large repos (>500 files) use SSE streaming instead.

```
GET    /api/repos/{repoId}/nodes
```
List all nodes. Query params:
- `type`: filter by node type (e.g., `function`, `class`, `api_endpoint`)
- `language`: filter by language (e.g., `python`, `typescript`)
- `q`: fuzzy name search

---

## Focus & Connectivity

```
GET    /api/repos/{repoId}/nodes/{nodeId}/connections
       ?depth=2&types=calls,imports
```
Ego graph for Focus Mode. Returns subgraph of nodes/edges within `depth` hops, filtered to `types` edge types.

```
GET    /api/repos/{repoId}/nodes/{nodeId}/impact
```
Full downstream impact chain — all nodes this node affects (descendants in directed graph).

```
GET    /api/repos/{repoId}/nodes/{nodeId}/dependencies
```
Full upstream dependency chain — all nodes this node depends on (ancestors in directed graph).

---

## Analysis

```
GET    /api/repos/{repoId}/analysis/circular-deps
```
Returns list of circular dependency cycles detected in the graph.

```
GET    /api/repos/{repoId}/analysis/dead-code
```
Returns nodes with zero incoming edges (unreferenced symbols).

```
GET    /api/repos/{repoId}/analysis/hotspots
```
Returns highest-connectivity nodes sorted by `connectionCount` descending.

---

## Export

```
POST   /api/repos/{repoId}/export
       body: { format: "png" | "svg" | "json" | "html", focusNodeId?: string }
```
Generates export artifact. Returns `{ url: string }` pointing to S3-compatible storage.
If `focusNodeId` is provided, exports only the focused subgraph.

---

## SSE Streaming (Large Repos)

```
GET    /api/repos/{repoId}/graph/stream
```
Server-Sent Events stream. Each event delivers a graph chunk:
```
event: graph_chunk
data: { nodes: GraphNode[], edges: GraphEdge[], progress: number }
```
Frontend should merge chunks into Zustand store and render progressively.

---

## Implementation Rules

- Every new feature needs a corresponding endpoint here before building the frontend component
- Each new endpoint requires a Pydantic request/response schema in `backend/app/models/schema.py`
- Add endpoint to the appropriate router file: `repos.py`, `nodes.py`, `analysis.py`, or `export.py`
