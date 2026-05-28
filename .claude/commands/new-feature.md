Implement a new feature for RepoMindMap end-to-end.

Feature to implement: $ARGUMENTS

Follow the four-layer rule — every feature requires all four:
1. **API endpoint** — add to the appropriate router in `backend/app/api/` (repos.py, nodes.py, analysis.py, or export.py)
2. **Pydantic schema** — add request/response models to `backend/app/models/schema.py`
3. **Frontend component** — add to `frontend/components/` (FileExplorer/ or MindMap/)
4. **Zustand state slice** — update `frontend/store/graphStore.ts` or `frontend/store/filterStore.ts`

Before implementing:
- Check `.claude/implementation-phases.md` to confirm this feature belongs to the current or earlier phase
- Check `.claude/data-models.md` — if the feature requires a new node or edge type, update the data model first
- Check `.claude/api-reference.md` — define the endpoint contract before writing backend code

After implementing:
- Update `.claude/api-reference.md` if a new endpoint was added
- Update `.claude/implementation-phases.md` to mark the task as complete (change `- [ ]` to `- [x]`)
