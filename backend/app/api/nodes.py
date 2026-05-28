from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query

from app.models.schema import GraphNode, RepoGraph
from app.services.repo_service import get_connections, get_dependencies, get_impact, get_repo

router = APIRouter(prefix="/api/repos/{repo_id}", tags=["nodes"])


@router.get("/nodes", response_model=list[GraphNode])
def list_nodes(repo_id: str, type: str | None = None, language: str | None = None, q: str | None = None) -> list[GraphNode]:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    nodes = repo.nodes
    if type:
        nodes = [node for node in nodes if node.type == type]
    if language:
        nodes = [node for node in nodes if node.language == language]
    if q:
        ql = q.lower()
        nodes = [node for node in nodes if ql in node.label.lower() or ql in node.id.lower()]
    return nodes


@router.get("/nodes/{node_id}/connections", response_model=RepoGraph)
def node_connections(repo_id: str, node_id: str, depth: int = Query(default=1, ge=1, le=5)) -> RepoGraph:
    graph = get_connections(repo_id=repo_id, node_id=node_id, depth=depth)
    if not graph:
        raise HTTPException(status_code=404, detail="Node or repository not found.")
    return graph


@router.get("/nodes/{node_id}/impact", response_model=list[str])
def node_impact(repo_id: str, node_id: str) -> list[str]:
    return get_impact(repo_id=repo_id, node_id=node_id)


@router.get("/nodes/{node_id}/dependencies", response_model=list[str])
def node_dependencies(repo_id: str, node_id: str) -> list[str]:
    return get_dependencies(repo_id=repo_id, node_id=node_id)
