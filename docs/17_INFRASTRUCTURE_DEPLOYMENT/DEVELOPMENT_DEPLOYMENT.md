# Development (local) Workflow

| Field | Value |
|---|---|
| Document ID | ZOV-17-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```bash
uv sync --group dev                 # installs workers-py (pywrangler)
uv run pytest                        # CPython tests (existing 15 pass on 3.12 in audit; pyproject requires >=3.13)
uv run pywrangler dev                # local Worker on http://localhost:8787
curl http://localhost:8787/health
```
Note: pyproject declares `requires-python >= 3.13`; the audit ran tests on CPython 3.12 via plain pytest successfully, but the official toolchain should use 3.13+.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [18_TESTING_QUALITY/TEST_STRATEGY.md](../18_TESTING_QUALITY/TEST_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
