from __future__ import annotations

from pathlib import Path


def resolve_local_path(path: str) -> Path:
    resolved = Path(path).expanduser().resolve()
    if not resolved.exists():
        raise ValueError(f"Path does not exist: {resolved}")
    if not resolved.is_dir():
        raise ValueError("localPath must point to a repository directory.")
    return resolved
