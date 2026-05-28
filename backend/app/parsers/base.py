from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from app.models.schema import GraphEdge, GraphNode
from app.parsers.js_parser import JavaScriptParser
from app.parsers.python_parser import PythonParser
from app.parsers.ts_parser import TypeScriptParser


class BaseParser(ABC):
    @abstractmethod
    def parse_file(self, filepath: str, content: str) -> list[GraphNode]:
        raise NotImplementedError

    @abstractmethod
    def extract_edges(self, nodes: list[GraphNode], content: str) -> list[GraphEdge]:
        raise NotImplementedError


def parser_for_file(path: str) -> BaseParser | None:
    suffix = Path(path).suffix.lower()
    if suffix == ".py":
        return PythonParser()
    if suffix in {".js", ".mjs", ".cjs", ".jsx"}:
        return JavaScriptParser()
    if suffix in {".ts", ".tsx"}:
        return TypeScriptParser()
    return None
