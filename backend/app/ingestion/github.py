from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlparse


def clone_public_repo(repo_url: str) -> Path:
    parsed = urlparse(repo_url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("repoUrl must be an http(s) URL.")
    if "github.com" not in parsed.netloc:
        raise ValueError("Phase 1 supports GitHub URLs only.")

    temp_dir = Path(tempfile.mkdtemp(prefix="repomindmap_repo_"))
    repo_name = Path(parsed.path).stem or "repo"
    target = temp_dir / repo_name
    subprocess.run(["git", "clone", "--depth", "1", repo_url, str(target)], check=True)
    return target


def cleanup_repo(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path, ignore_errors=True)
