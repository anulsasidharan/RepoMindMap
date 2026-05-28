from __future__ import annotations

from pathlib import Path
from uuid import uuid4

from app.graph.analyzer import downstream_impact, focus_subgraph, upstream_dependencies
from app.graph.builder import build_graph
from app.graph.serializer import to_repo_graph
from app.ingestion.github import clone_public_repo
from app.ingestion.local import resolve_local_path
from app.models.schema import GraphEdge, GraphNode, RepoGraph
from app.parsers.base import parser_for_file

repo_store: dict[str, RepoGraph] = {}
repo_status: dict[str, str] = {}


def _iter_supported_files(root: Path) -> list[Path]:
    extensions = {".py", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"}
    return [path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in extensions]


def parse_repository(repo_url: str | None = None, local_path: str | None = None) -> str:
    repo_id = str(uuid4())
    repo_status[repo_id] = "parsing"

    root = clone_public_repo(repo_url) if repo_url else resolve_local_path(local_path or "")
    files = _iter_supported_files(root)

    all_nodes: list[GraphNode] = []
    all_edges: list[GraphEdge] = []

    for path in files:
        rel_path = str(path.relative_to(root)).replace("\\", "/")
        parser = parser_for_file(rel_path)
        if not parser:
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        nodes = parser.parse_file(rel_path, content)
        edges = parser.extract_edges(nodes, content)
        all_nodes.extend(nodes)
        all_edges.extend(edges)

    graph = build_graph(all_nodes, all_edges)
    # Read back normalized nodes with updated connection counts.
    nodes = [GraphNode(**graph.nodes[node_id]) for node_id in graph.nodes]
    edges = [
        GraphEdge(**graph.edges[source, target])
        for source, target in graph.edges
    ]

    repo_graph = to_repo_graph(repo_id=repo_id, repo_url=repo_url, nodes=nodes, edges=edges)
    repo_store[repo_id] = repo_graph
    repo_status[repo_id] = "done"
    return repo_id


def get_repo(repo_id: str) -> RepoGraph | None:
    return repo_store.get(repo_id)


def get_connections(repo_id: str, node_id: str, depth: int) -> RepoGraph | None:
    repo_graph = repo_store.get(repo_id)
    if not repo_graph:
        return None
    graph = build_graph(repo_graph.nodes, repo_graph.edges)
    sub = focus_subgraph(graph, node_id=node_id, depth=depth)
    nodes = [GraphNode(**sub.nodes[n]) for n in sub.nodes]
    edges = [GraphEdge(**sub.edges[s, t]) for s, t in sub.edges]
    return to_repo_graph(repo_id=repo_id, nodes=nodes, edges=edges, repo_url=repo_graph.repoUrl)


def get_impact(repo_id: str, node_id: str) -> list[str]:
    repo_graph = repo_store[repo_id]
    graph = build_graph(repo_graph.nodes, repo_graph.edges)
    return sorted(downstream_impact(graph, node_id))


def get_dependencies(repo_id: str, node_id: str) -> list[str]:
    repo_graph = repo_store[repo_id]
    graph = build_graph(repo_graph.nodes, repo_graph.edges)
    return sorted(upstream_dependencies(graph, node_id))
