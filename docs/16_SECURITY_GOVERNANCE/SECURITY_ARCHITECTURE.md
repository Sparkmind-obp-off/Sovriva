# Security Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-16-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
flowchart LR
  U[Browser] -->|TLS| CF[Cloudflare edge: WAF/rate rules where available]
  CF --> W[Worker: authn -> authz -> validation -> service]
  W --> D1[(D1)]
  W --> R2[(R2)]
  W -->|signed| WH[Webhooks in]
  W -->|allowlisted, timeouts| EXT[Providers out]
  S[Secrets store - wrangler secret] -.bindings.-> W
```
Layers: edge (TLS, DDoS), identity (Clerk), authorization (membership + matrix), data (tenant FKs, encryption of PII fields), AI guardrails, human approvals, audit, secret management, incident response. Builds on existing `docs/SECURITY_AND_APPROVALS.md`.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/THREAT_MODEL.md](THREAT_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
