# UI Components

## Layout

```
┌─────────────────────────────────────────────────────────────────────┐
│  RepoMindMap         [Repo URL / Upload ZIP]   [Parse]  [Export ▾]  │
├───────────────┬─────────────────────────────────────────────────────┤
│  EXPLORER     │  View: [Overview] [Module] [File] [Function] [Flow] │
│  ───────────  │  Filter: [✓Imports][✓Calls][✓Events][✓DB][✓Ext]   │
│  🔍 Search    │─────────────────────────────────────────────────────│
│               │                                                      │
│  📁 src/      │                                                      │
│   📄 app.py   │            [Interactive Mind Map Canvas]            │
│    🔷 App     │                                                      │
│      ƒ run()  │      ●───────────────────●                          │
│      ƒ init() │      │  [node]     [node]│                          │
│   📄 db.py    │      └──────────●────────┘                          │
│    🔷 DBConn  │                 │                                    │
│      ƒ query  │        ●────────●────────●                          │
│      ƒ close  │                                                      │
│    🗄 UserMdl │                [mini-map]                            │
│   🌐 /users   │                                                      │
│  📦 redis     │  [Focus: query()]  [Show All]  [Isolate]  [Restore] │
└───────────────┴─────────────────────────────────────────────────────┘
```

---

## Left Explorer Panel (`frontend/components/FileExplorer/`)

### Tree Structure Example

```
Repository
├── 📁 src/
│   ├── 📄 app.py
│   │   ├── 🔷 AppClass
│   │   │   ├── ƒ __init__()
│   │   │   └── ƒ run()
│   │   └── ƒ main()
│   └── 📄 db.py
│       ├── 🔷 DBConnection
│       │   ├── ƒ query()
│       │   └── ƒ close()
│       └── 🗄 UserModel
├── 📁 api/
│   └── 📄 routes.py
│       └── 🌐 POST /users
└── 📦 external: redis
```

### Icon Map

| Icon | Node Type     |
|------|---------------|
| 📁   | folder        |
| 📄   | file          |
| 🔷   | class         |
| ƒ    | function      |
| 🌐   | api_endpoint  |
| 🗄   | database_model|
| 📦   | external      |

### Features
- Collapsible tree with file → class → function hierarchy
- Fuzzy search bar (Fuse.js) across all symbols
- Click any symbol → triggers Focus Mode on the canvas
- Badge showing connection count per node (e.g., "12 connections")
- Symbol type filter (show only functions, only classes, etc.)

---

## Mind Map Canvas (`frontend/components/MindMap/`)

### Visual Design Rules
- Node size proportional to `connectionCount`
- Node color by type (consistent with icon map above)
- Edge styles: solid (direct call), dashed (import), dotted (dynamic/indirect)
- Directional arrows showing data/call flow
- Hover tooltip: file path, line number, docstring snippet, connection count

### Visualization Modes

| Mode              | Description                                        |
|-------------------|----------------------------------------------------|
| Repository Overview | Top-level folders/modules, high-level connections |
| Module View       | All files and classes within a selected module     |
| File View         | All symbols within a file                         |
| Function View     | Selected function + full dependency neighborhood   |
| Execution Flow    | Trace the call chain of a specific operation       |
| Dependency View   | Upstream vs downstream of selected node            |

---

## Focus Mode (`frontend/store/graphStore.ts` + `GraphCanvas.tsx`)

### Cytoscape.js Pattern

```typescript
// Dim everything, then restore only the focused subgraph
cy.elements().addClass('dimmed');
const focused = cy.$(`#${nodeId}`).closedNeighborhood();
focused.removeClass('dimmed').addClass('focused');

// CSS classes:
// .dimmed  → opacity: 0.10, pointer-events: none
// .focused → opacity: 1.0, border: 2px solid var(--accent), box-shadow: glow
```

### Depth Selector Behavior
- **1-hop**: direct neighbors only
- **2-hop**: neighbors of neighbors
- **Full chain**: complete transitive dependency tree (use `nx.descendants` / `nx.ancestors` via API)

### Focus Mode Controls

| Control          | Action                                        |
|------------------|-----------------------------------------------|
| `Focus: [name]`  | Activate focus on selected node               |
| `Show All`       | Restore full graph visibility                 |
| `Isolate`        | Completely hide all non-connected nodes       |
| `Restore`        | Bring hidden nodes back                       |
| Ctrl+click       | Overlay connectivity maps of multiple nodes   |

### Impact Analysis Panel (Focus Mode Extended)
When a node is selected, show:
- **Upstream**: what does this node depend on?
- **Downstream**: what does this node affect?
- **Impacted files** list sorted by connection distance
- **Execution path** visualization
- **Dead end detection**: is this function called by anything?

---

## Connection Filter Bar (`frontend/components/MindMap/FilterBar.tsx`)

Checkboxes to toggle edge type visibility:
- [ ] Imports
- [ ] Function calls
- [ ] Inheritance / Implements
- [ ] Publishes / Subscribes (events)
- [ ] Reads / Writes (database)
- [ ] External dependencies

Additional controls:
- Hide external library nodes entirely
- Filter visible nodes by language or file extension

Filter state lives in `frontend/store/filterStore.ts` (Zustand). Toggling a filter must NOT trigger a re-fetch — apply client-side via Cytoscape class toggling for < 200ms response.

---

## Export & Share

Export mind map as:
- PNG / SVG — static snapshot of current view
- JSON — full graph data for re-import
- Interactive HTML — self-contained, shareable, no backend needed

Also:
- Copy shareable session link
- Export focused subgraph only (current Focus Mode selection)
