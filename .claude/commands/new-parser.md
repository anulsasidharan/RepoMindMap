Scaffold a new language parser for RepoMindMap.

Language to add: $ARGUMENTS

Steps to follow:
1. Create `backend/app/parsers/{language}_parser.py` implementing the `BaseParser` interface from `backend/app/parsers/base.py`
2. The parser must implement:
   - `parse_file(self, filepath: str, content: str) -> list[GraphNode]`
   - `extract_edges(self, nodes: list[GraphNode], content: str) -> list[GraphEdge]`
3. Use `tree-sitter-{language}` for AST parsing — never regex
4. Emit nodes with IDs following the `"filepath::ClassName::methodName"` convention
5. Detect and emit all required edge types: imports, calls, extends, implements, reads, writes, publishes, subscribes
6. Register the parser in the language detection logic in `backend/app/parsers/base.py`
7. Create test fixtures under `backend/tests/parsers/fixtures/{language}/` with at least one real-world sample file
8. Update the supported languages table in `.claude/parsers.md` with the new language, parser strategy, and phase

Do NOT add the language to the data model — node and edge types are already defined in `.claude/data-models.md` and `backend/app/models/schema.py`. Only add the parser implementation.
