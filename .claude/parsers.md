# Parser System

## Input Sources

- Git repository URL (GitHub, GitLab, Bitbucket) — handled by `backend/app/ingestion/github.py`
- Local repository path — handled by `backend/app/ingestion/local.py`
- Uploaded ZIP file — handled by `backend/app/ingestion/local.py`

## Supported Languages

| Language   | Parser Strategy                                 | Phase |
|------------|-------------------------------------------------|-------|
| Python     | `ast` (built-in) + `libcst` + `tree-sitter-python` | 1  |
| JavaScript | Babel parser + `tree-sitter-javascript`         | 1     |
| TypeScript | TypeScript Compiler API + `tree-sitter-typescript` | 1  |
| Java       | `tree-sitter-java`                              | 2     |
| Go         | `tree-sitter-go`                                | 2     |
| C#         | `tree-sitter-c-sharp`                           | 2     |
| Kotlin     | `tree-sitter-kotlin`                            | 2     |
| Rust       | `tree-sitter-rust`                              | 2     |
| Ruby       | `tree-sitter-ruby`                              | 3     |

## BaseParser Interface

Every language parser must implement this interface (`backend/app/parsers/base.py`):

```python
class BaseParser:
    def parse_file(self, filepath: str, content: str) -> list[GraphNode]: ...
    def extract_edges(self, nodes: list[GraphNode], content: str) -> list[GraphEdge]: ...
```

## Parser Responsibilities

Each parser must identify and emit:

- Repository structure (folders, files, modules, packages)
- Import / require statements → `imports` edges
- Function definitions and function calls → `calls` edges
- Class inheritance → `extends` edges
- Interface implementation → `implements` edges
- API routes (Flask, FastAPI, Express, etc.) → `api_endpoint` nodes
- Database interactions (SQLAlchemy, Prisma, Django ORM) → `reads` / `writes` edges
- Async / event communication (emit, publish, subscribe) → `publishes` / `subscribes` edges
- Full dependency metadata per symbol (file path, line numbers, docstring)

## Parsing Strategy

**Always use AST-based parsing — never regex.**

Regex breaks on:
- Multiline strings
- Dynamic imports
- Decorators and metaprogramming
- Nested functions and closures

Use `tree-sitter` universally — it handles partial/malformed code gracefully, which is critical for large enterprise repos. For Python, supplement with `ast`/`libcst` for richer semantic analysis. For TypeScript, supplement with the TypeScript Compiler API for full type resolution.

## Adding a New Language Parser

1. Create `backend/app/parsers/{language}_parser.py` implementing `BaseParser`
2. Install the `tree-sitter-{language}` grammar package
3. Register the parser in the language detection switch in `backend/app/parsers/base.py`
4. Add the language to the supported languages table above (with correct phase)
5. Add test fixtures in `backend/tests/parsers/fixtures/{language}/`
6. Verify the parser emits correct node IDs following the `"filepath::ClassName::methodName"` convention

Do not proceed to the next phase's language until the current phase's parsers pass integration tests against real repos.
