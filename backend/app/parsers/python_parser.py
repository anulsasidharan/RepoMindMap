from __future__ import annotations

import ast

from app.models.schema import GraphEdge, GraphNode


class PythonParser:
    def parse_file(self, filepath: str, content: str) -> list[GraphNode]:
        nodes: list[GraphNode] = [
            GraphNode(
                id=filepath,
                label=filepath.split("/")[-1],
                type="file",
                language="python",
                filePath=filepath,
            )
        ]
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return nodes

        for item in tree.body:
            if isinstance(item, ast.ClassDef):
                class_id = f"{filepath}::{item.name}"
                nodes.append(
                    GraphNode(
                        id=class_id,
                        label=item.name,
                        type="class",
                        language="python",
                        filePath=filepath,
                        lineStart=item.lineno,
                        lineEnd=getattr(item, "end_lineno", item.lineno),
                    )
                )
                for child in item.body:
                    if isinstance(child, ast.FunctionDef):
                        method_id = f"{class_id}::{child.name}"
                        nodes.append(
                            GraphNode(
                                id=method_id,
                                label=child.name,
                                type="method",
                                language="python",
                                filePath=filepath,
                                lineStart=child.lineno,
                                lineEnd=getattr(child, "end_lineno", child.lineno),
                            )
                        )
            if isinstance(item, ast.FunctionDef):
                fn_id = f"{filepath}::{item.name}"
                nodes.append(
                    GraphNode(
                        id=fn_id,
                        label=item.name,
                        type="function",
                        language="python",
                        filePath=filepath,
                        lineStart=item.lineno,
                        lineEnd=getattr(item, "end_lineno", item.lineno),
                    )
                )
        return nodes

    def extract_edges(self, nodes: list[GraphNode], content: str) -> list[GraphEdge]:
        edges: list[GraphEdge] = []
        node_ids = {node.id for node in nodes}
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return edges

        file_id = next((node.id for node in nodes if node.type == "file"), None)
        if not file_id:
            return edges

        for parsed in ast.walk(tree):
            if isinstance(parsed, ast.Import):
                for name in parsed.names:
                    target = f"external::{name.name.split('.')[0]}"
                    if target not in node_ids:
                        nodes.append(
                            GraphNode(
                                id=target,
                                label=name.name,
                                type="external",
                                language="python",
                                filePath="external",
                                isExternal=True,
                            )
                        )
                        node_ids.add(target)
                    edges.append(
                        GraphEdge(
                            id=f"{file_id}->{target}:imports",
                            source=file_id,
                            target=target,
                            type="imports",
                        )
                    )
        return edges
