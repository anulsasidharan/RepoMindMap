from __future__ import annotations

import networkx as nx


def focus_subgraph(graph: nx.DiGraph, node_id: str, depth: int) -> nx.DiGraph:
    return nx.ego_graph(graph, node_id, radius=depth)


def upstream_dependencies(graph: nx.DiGraph, node_id: str) -> set[str]:
    return nx.ancestors(graph, node_id)


def downstream_impact(graph: nx.DiGraph, node_id: str) -> set[str]:
    return nx.descendants(graph, node_id)


def circular_dependencies(graph: nx.DiGraph) -> list[list[str]]:
    return [cycle for cycle in nx.simple_cycles(graph) if len(cycle) > 1]


def dead_code_nodes(graph: nx.DiGraph) -> list[str]:
    return [
        node
        for node in graph.nodes
        if graph.in_degree(node) == 0 and graph.nodes[node].get("type") in {"function", "method"}
    ]


def hotspots(graph: nx.DiGraph, limit: int = 50) -> list[str]:
    return sorted(graph.nodes, key=lambda node: graph.degree(node), reverse=True)[:limit]
