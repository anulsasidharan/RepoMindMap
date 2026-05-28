# Data Models

## TypeScript Interfaces (Frontend + API Contract)

### GraphNode

```typescript
interface GraphNode {
  id: string;           // unique: "filepath::ClassName::methodName"
  label: string;        // display name
  type: "repository" | "folder" | "file" | "module" | "class" | "function"
      | "method" | "api_endpoint" | "database_model" | "queue_event" | "external";
  language: string;
  filePath: string;
  lineStart: number;
  lineEnd: number;
  docstring?: string;
  isExternal: boolean;  // node_modules / stdlib
  connectionCount: number;
  metadata: Record<string, any>;
}
```

### GraphEdge

```typescript
interface GraphEdge {
  id: string;
  source: string;       // node id
  target: string;       // node id
  type: "imports" | "calls" | "extends" | "implements" | "depends_on"
      | "triggers" | "publishes" | "subscribes" | "reads" | "writes" | "dynamic";
  weight: number;       // call frequency if analyzable
  isDirect: boolean;
}
```

### RepoGraph

```typescript
interface RepoGraph {
  repoId: string;
  repoUrl?: string;
  commitSha?: string;
  languages: string[];
  nodes: GraphNode[];
  edges: GraphEdge[];
  parsedAt: string;     // ISO timestamp
  stats: {
    totalFiles: number;
    totalFunctions: number;
    totalClasses: number;
    totalApiRoutes: number;
    totalEdges: number;
  };
}
```

## Python Pydantic Models (Backend — `backend/app/models/schema.py`)

Mirror the TypeScript interfaces above as Pydantic `BaseModel` classes. Field names and types must stay in sync with the TypeScript interfaces — the serializer (`graph/serializer.py`) bridges the two.

## Node ID Convention

Node IDs follow the pattern: `"filepath::ClassName::methodName"`

- File node: `"src/app.py"`
- Class node: `"src/app.py::AppClass"`
- Method node: `"src/app.py::AppClass::run"`
- Function node: `"src/app.py::main"`
- API endpoint: `"api/routes.py::POST /users"`
- External: `"external::redis"`

## Adding New Node or Edge Types

1. Add the new type literal to `GraphNode.type` or `GraphEdge.type` in this file
2. Update the Pydantic schema in `backend/app/models/schema.py`
3. Update the graph builder (`backend/app/graph/builder.py`) to emit the new type
4. Update Cytoscape style definitions (`frontend/lib/cytoscapeUtils.ts`) for visual rendering
5. Add icon mapping in `frontend/components/FileExplorer/TreeNode.tsx`

Always add to the data model before implementing parser support — the model is the contract.
