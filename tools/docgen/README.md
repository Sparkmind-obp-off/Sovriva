# docgen

Generator for the ZOVRENA Master Documentation System (`docs/00_*` .. `docs/23_*` and
`docs/ZOVRENA_MASTER_BLUEPRINT.md`). Structured IDs (BO, FR, AC, SCR, API, entities, WF, TC)
live in `data.py` so every document stays consistent with the traceability matrix.

```bash
python3 tools/docgen/build.py   # rewrites generated docs, prints broken-link count
```

Pre-existing docs (`docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, ...) are never touched.
Documentation tooling only - not application code.
