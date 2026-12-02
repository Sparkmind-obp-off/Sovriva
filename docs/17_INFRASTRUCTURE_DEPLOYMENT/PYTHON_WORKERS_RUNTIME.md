# Python Workers Runtime

| Field | Value |
|---|---|
| Document ID | ZOV-17-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Aspect | Fact | Source |
|---|---|---|
| Status | Generally available (Sep 2026) | SRC-003 |
| Tooling | `uv run pywrangler dev` / `uv run pywrangler deploy`; dependencies bundled on deploy | SRC-002 |
| Packages | Pure-Python, PyEmscripten wheels, Pyodide-bundled | SRC-002 |
| Entry | `class Default(WorkerEntrypoint): async def fetch(self, request)` (existing src/entry.py) | SRC-016 |
| ASGI/WSGI | workers.asgi / workers.wsgi connectors available | SRC-003 |
| Limits (Free) | 10 ms CPU/request, 128 MB memory, 1 s startup, 64 MiB bundle, 50 subrequests | SRC-004 |
| Compatibility flag | `python_workers` (existing wrangler.jsonc) | SRC-016 |

The local machine requires `uv` and Node (for wrangler). Local verification of the existing entry point was NOT performed in this phase (no pywrangler installed in the sandbox audit).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md](../07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
