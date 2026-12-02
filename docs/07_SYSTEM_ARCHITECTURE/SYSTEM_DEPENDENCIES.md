# System Dependencies

| Field | Value |
|---|---|
| Document ID | ZOV-07-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Dependency | Type | Criticality | Fallback | Cost class |
|---|---|---|---|---|
| Cloudflare Workers/D1/R2 | Platform | Critical | None (accepted lock-in, mitigated by SQLite portability) | FREE TIER |
| Clerk | Identity SaaS | Critical for ops | Replace verifier adapter with another OIDC provider | FREE TIER (not verified) |
| LangGraph / langchain-core | Library | High for agents | Domain mock workflow runs without LangGraph (existing) | Free (OSS) |
| langgraph-checkpoint-cloudflare-d1 | Library | High for agents | Custom D1 saver implementing BaseCheckpointSaver | Free (MIT) |
| Research providers | SaaS | Medium | Mock / manual evidence entry | PAID or FREE TIER (unverified) |
| LLM provider | SaaS / Workers AI | Medium | Deterministic templates | Unverified |
| Payment gateway | SaaS | Critical in Pilot | Marketplace checkout | Per-transaction fee (SRC-012) |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md](../14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
