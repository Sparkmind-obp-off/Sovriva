# Model Integration

| Field | Value |
|---|---|
| Document ID | ZOV-13-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## ModelPort (our interface)
```python
class ModelPort(Protocol):
    async def generate_structured(self, *, task: str, prompt_id: str, variables: dict, schema: type) -> dict: ...
```
Adapters: `TemplateModel` (deterministic fixture, default), `WorkersAIModel` via `langchain_cloudflare.ChatCloudflareWorkersAI(binding=env.AI)` (candidate - Workers AI pricing/free allocation NOT VERIFIED), other providers only after approval.

Model selection is configuration; no model name is hard-coded in nodes.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/AI_MODEL_PROVIDERS.md](../14_PROVIDER_INTEGRATION/AI_MODEL_PROVIDERS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
