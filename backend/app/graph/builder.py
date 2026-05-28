from __future__ import annotations

import networkx as nx

from app.models.schema import GraphEdge, GraphNode


def build_graph(nodes: list[GraphNode], edges: list[GraphEdge]) -> nx.DiGraph:
    graph = nx.DiGraph()

    for node in nodes:
        graph.add_node(node.id, **node.model_dump())

    for edge in edges:
        if edge.source in graph.nodes and edge.target in graph.nodes:
            graph.add_edge(edge.source, edge.target, **edge.model_dump())

    for node_id in graph.nodes:
        graph.nodes[node_id]["connectionCount"] = graph.in_degree(node_id) + graph.out_degree(node_id)

    return graph
