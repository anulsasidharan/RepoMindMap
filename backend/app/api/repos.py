from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.models.schema import ParseRepoRequest, ParseRepoResponse, RepoGraph
from app.services.repo_service import get_repo, parse_repository, repo_status

router = APIRouter(prefix="/api/repos", tags=["repos"])


@router.post("/parse", response_model=ParseRepoResponse)
def parse_repo(payload: ParseRepoRequest) -> ParseRepoResponse:
    if not payload.repoUrl and not payload.localPath:
        raise HTTPException(status_code=400, detail="Provide repoUrl or localPath.")
    repo_id = parse_repository(repo_url=payload.repoUrl, local_path=payload.localPath)
    return ParseRepoResponse(repoId=repo_id, status=repo_status.get(repo_id, "queued"))


@router.get("/{repo_id}", response_model=RepoGraph)
def repo_status_endpoint(repo_id: str) -> RepoGraph:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    return repo


@router.get("/{repo_id}/graph", response_model=RepoGraph)
def repo_graph_endpoint(repo_id: str) -> RepoGraph:
    repo = get_repo(repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found.")
    return repo
