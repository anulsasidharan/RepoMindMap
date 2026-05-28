from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/repos/{repo_id}", tags=["export"])


class ExportRequest(BaseModel):
    format: Literal["png", "svg", "json", "html"]
    focusNodeId: str | None = None


class ExportResponse(BaseModel):
    url: str


@router.post("/export", response_model=ExportResponse)
def export_graph(repo_id: str, payload: ExportRequest) -> ExportResponse:
    return ExportResponse(url=f"/exports/{repo_id}.{payload.format}")
