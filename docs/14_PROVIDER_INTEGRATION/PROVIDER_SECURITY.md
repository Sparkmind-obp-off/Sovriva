# Provider Security

| Field | Value |
|---|---|
| Document ID | ZOV-14-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Secrets only via `wrangler secret put` by owner; names listed in SECRETS_AND_BINDINGS.
- Outbound allowlist of provider hostnames in adapters.
- Response size caps; content treated as untrusted.
- Webhook signature verification + replay protection.
- Data minimization: never send customer PII to research/LLM providers.
- Kill switch checked before each call.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md](../16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
