# Threat Model (STRIDE)

| Field | Value |
|---|---|
| Document ID | ZOV-16-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Threat | STRIDE | Asset | Mitigation | Residual |
|---|---|---|---|---|---|
| TM-01 | Forged/expired session token | S | Ops API | Signature/iss/exp/azp verification; fail closed | Low |
| TM-02 | Cross-tenant data access (IDOR) | I/E | All data | Membership check, composite FKs, 404 across tenants | Low |
| TM-03 | Privilege escalation via role change | E | Members | Owner-only owner grant; audit | Low |
| TM-04 | Webhook spoofing/replay | S/T | Payments | Signature + event-id dedupe | Low |
| TM-05 | Prompt injection through provider content | T/E | Agent decisions | Content-as-data, schema outputs, deterministic routing, no tool exec from content | Medium |
| TM-06 | Secret leakage in logs/repo | I | Credentials | Redaction, gitignore, secret store | Low |
| TM-07 | Price manipulation by operator | T | Revenue | Owner approval, audit, diff view | Low |
| TM-08 | Agent cost runaway | D (financial) | Budget | Budgets, daily limits, kill switch | Low |
| TM-09 | Checkout spam / fake orders | D | Ops capacity | Rate limits, CAPTCHA option (Turnstile - free, verify) | Medium |
| TM-10 | XSS via product/provider content | T | Customers/operators | Output encoding, CSP, sanitization | Low |
| TM-11 | Repudiation of approvals | R | Governance | Immutable audit with actor, note, timestamp | Low |
| TM-12 | D1 quota exhaustion (DoS) | D | Availability | Caching, rate limits, monitoring | Medium |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md](SECURITY_ARCHITECTURE.md)
- [18_TESTING_QUALITY/SECURITY_TESTING.md](../18_TESTING_QUALITY/SECURITY_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
