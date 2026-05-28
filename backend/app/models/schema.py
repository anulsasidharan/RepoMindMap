from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


NodeType = Literal[
    "repository",
    "folder",
    "file",
    "module",
    "class",
    "function",
    "method",
    "api_endpoint",
    "database_model",
    "queue_event",
    "external",
]

EdgeType = Literal[
    "imports",
    "calls",
    "extends",
    "implements",
    "depends_on",
    "triggers",
    "publishes",
    "subscribes",
    "reads",
    "writes",
    "dynamic",
]


class GraphNode(BaseModel):
    id: str
    label: str
    type: NodeType
    language: str
    filePath: str
    lineStart: int = 0
    lineEnd: int = 0
    docstring: str | None = None
    isExternal: bool = False
    connectionCount: int = 0
    metadata: dict[str, Any] = Field(default_factory=dict)


class GraphEdge(BaseModel):
    id: str
    source: str
    target: str
    type: EdgeType
    weight: float = 1.0
    isDirect: bool = True


class RepoStats(BaseModel):
    totalFiles: int = 0
    totalFunctions: int = 0
    totalClasses: int = 0
    totalApiRoutes: int = 0
    totalEdges: int = 0


class RepoGraph(BaseModel):
    repoId: str
    repoUrl: str | None = None
    commitSha: str | None = None
    languages: list[str] = Field(default_factory=list)
    nodes: list[GraphNode] = Field(default_factory=list)
    edges: list[GraphEdge] = Field(default_factory=list)
    parsedAt: datetime = Field(default_factory=datetime.utcnow)
    stats: RepoStats = Field(default_factory=RepoStats)


class ParseRepoRequest(BaseModel):
    repoUrl: str | None = None
    zipFile: str | None = None
    localPath: str | None = None


class ParseRepoResponse(BaseModel):
    repoId: str
    status: Literal["queued", "parsing", "done", "error"]
