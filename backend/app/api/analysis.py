from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.graph.analyzer import circular_dependencies, dead_code_nodes, hotspots
from app.graph.builder import build_graph
from app.services.repo_service import get_repo

router = APIRouter(prefix="/api/repos/{repo_id}/analysis", tags=["analysis"])


@router.get("/circular-deps", response_model=list[list[str]])
def circular_deps(repo_id: str) -> list[list[str]]:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    return circular_dependencies(build_graph(repo.nodes, repo.edges))


@router.get("/dead-code", response_model=list[str])
def dead_code(repo_id: str) -> list[str]:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    return dead_code_nodes(build_graph(repo.nodes, repo.edges))


@router.get("/hotspots", response_model=list[str])
def hotspot_nodes(repo_id: str) -> list[str]:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    return hotspots(build_graph(repo.nodes, repo.edges))
