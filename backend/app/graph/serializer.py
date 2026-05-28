from __future__ import annotations

from app.models.schema import GraphEdge, GraphNode, RepoGraph, RepoStats


def to_repo_graph(
    repo_id: str,
    nodes: list[GraphNode],
    edges: list[GraphEdge],
    repo_url: str | None = None,
    commit_sha: str | None = None,
) -> RepoGraph:
    stats = RepoStats(
        totalFiles=sum(1 for node in nodes if node.type == "file"),
        totalFunctions=sum(1 for node in nodes if node.type in {"function", "method"}),
        totalClasses=sum(1 for node in nodes if node.type == "class"),
        totalApiRoutes=sum(1 for node in nodes if node.type == "api_endpoint"),
        totalEdges=len(edges),
    )
    return RepoGraph(
        repoId=repo_id,
        repoUrl=repo_url,
        commitSha=commit_sha,
        languages=sorted({node.language for node in nodes if node.language}),
        nodes=nodes,
        edges=edges,
        stats=stats,
    )
