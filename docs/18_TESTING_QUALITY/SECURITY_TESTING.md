# Security Testing

| Field | Value |
|---|---|
| Document ID | ZOV-18-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Test | Threat | Method |
|---|---|---|
| Token forgery/expiry/azp mismatch | TM-01 | Unit with generated keys |
| Cross-tenant IDOR on every resource | TM-02 | API tests |
| Role escalation | TM-03 | API tests |
| Webhook signature/replay | TM-04 | Contract tests |
| Prompt injection fixtures | TM-05 | Graph tests |
| Secret scan before commit | TM-06 | git grep patterns / gitleaks (free) locally |
| XSS payloads in product/provider content | TM-10 | E2E |
| Rate limit checks | TM-09 | Scripted requests on staging |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/THREAT_MODEL.md](../16_SECURITY_GOVERNANCE/THREAT_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
