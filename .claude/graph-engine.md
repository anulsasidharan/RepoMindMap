# Graph Engine

## Node Types

| Node Type        | Description                              |
|------------------|------------------------------------------|
| `repository`     | Root node — the entire repo              |
| `folder`         | Directory grouping                       |
| `file`           | Source file                              |
| `module`         | Package or namespace                     |
| `class`          | Class definition                         |
| `function`       | Function or method                       |
| `api_endpoint`   | REST/GraphQL/gRPC route                  |
| `database_model` | ORM model or schema definition           |
| `queue_event`    | Message queue / event topic              |
| `external`       | Third-party library / stdlib             |

## Edge Types

| Edge Type    | Meaning                                |
|--------------|----------------------------------------|
| `imports`    | File/module imports another            |
| `calls`      | Function invokes another function      |
| `extends`    | Class inherits from another            |
| `implements` | Class implements interface             |
| `depends_on` | General dependency relationship        |
| `triggers`   | Function triggers an event or job      |
| `publishes`  | Publishes to queue/event bus           |
| `subscribes` | Subscribes to queue/event bus          |
| `reads`      | Reads from database model              |
| `writes`     | Writes to database model               |
| `dynamic`    | Runtime-resolved / indirect            |

## Graph Construction (`backend/app/graph/builder.py`)

The builder takes parsed AST output from all language parsers and constructs a `networkx.DiGraph`:

1. Create one node per symbol (file, class, function, API endpoint, etc.)
2. Deduplicate nodes by ID (`"filepath::ClassName::methodName"` convention)
3. Add typed directed edges between nodes
4. Compute `connectionCount` (in-degree + out-degree) for each node
5. Serialize via `graph/serializer.py` → JSON for frontend / Redis cache

## Graph Connectivity Queries (`backend/app/graph/analyzer.py`)

Three networkx patterns cover all Focus Mode and impact analysis use cases:

```python
import networkx as nx

# 1. Ego graph — node + all neighbors within N hops (Focus Mode depth selector)
subgraph = nx.ego_graph(G, node_id, radius=depth)

# 2. Ancestors — what does this node depend on? (upstream / dependencies endpoint)
upstream = nx.ancestors(G, node_id)

# 3. Descendants — what does this node affect? (downstream / impact endpoint)
downstream = nx.descendants(G, node_id)
```

## Circular Dependency Detection

```python
cycles = list(nx.simple_cycles(G))
```

Filter to meaningful cycles (ignore single-node self-loops). Return sorted by cycle length.

## Dead Code Detection

```python
dead_nodes = [n for n in G.nodes if G.in_degree(n) == 0 and G.nodes[n]['type'] == 'function']
```

Exclude `api_endpoint` nodes (they have no in-edges by design — called externally).

## Hotspot Analysis

```python
hotspots = sorted(G.nodes, key=lambda n: G.degree(n), reverse=True)[:50]
```

## Redis Caching

Cache key: `graph:{repoId}:{commitSha}`
- Store serialized graph JSON in Redis after first parse
- TTL: 24 hours (configurable)
- Invalidate on new commit SHA
- For repos > 500 files, cache individual subgraphs per node for Focus Mode queries
