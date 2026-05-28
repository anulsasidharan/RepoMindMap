from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analysis import router as analysis_router
from app.api.export import router as export_router
from app.api.nodes import router as nodes_router
from app.api.repos import router as repos_router

app = FastAPI(title="RepoMindMap API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(repos_router)
app.include_router(nodes_router)
app.include_router(analysis_router)
app.include_router(export_router)


@app.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}
