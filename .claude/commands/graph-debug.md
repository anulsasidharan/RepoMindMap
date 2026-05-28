Debug a graph connectivity issue for a specific node in RepoMindMap.

Node to debug: $ARGUMENTS

Steps:
1. Look at `backend/app/graph/analyzer.py` and verify the three networkx query patterns are correctly implemented:
   - `nx.ego_graph(G, node_id, radius=depth)` for Focus Mode
   - `nx.ancestors(G, node_id)` for upstream dependencies
   - `nx.descendants(G, node_id)` for downstream impact

2. Check `backend/app/graph/builder.py` to verify:
   - The node ID for the specified symbol follows the `"filepath::ClassName::methodName"` convention
   - Edges are being added with the correct direction (source → target)
   - Edge types match the allowed types in `.claude/data-models.md`

3. Check `frontend/components/MindMap/GraphCanvas.tsx` to verify:
   - The Cytoscape Focus Mode pattern is applied correctly (dimmed/focused CSS classes)
   - The depth selector correctly calls the `/connections?depth=N` endpoint
   - Multi-select (Ctrl+click) correctly overlays multiple ego graphs

4. Report:
   - Whether the node exists in the graph with the correct ID
   - Incoming and outgoing edge counts and types
   - Any edges with missing or null source/target node IDs
   - Whether Focus Mode activates within 200ms (check for unnecessary re-renders)
