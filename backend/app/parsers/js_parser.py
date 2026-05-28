from __future__ import annotations

from app.models.schema import GraphEdge, GraphNode


class JavaScriptParser:
    def parse_file(self, filepath: str, content: str) -> list[GraphNode]:
        return [
            GraphNode(
                id=filepath,
                label=filepath.split("/")[-1],
                type="file",
                language="javascript",
                filePath=filepath,
            )
        ]

    def extract_edges(self, nodes: list[GraphNode], content: str) -> list[GraphEdge]:
        return []
