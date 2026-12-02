# SSL/TLS

| Field | Value |
|---|---|
| Document ID | ZOV-17-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Cloudflare Universal SSL for zone (edge certificates) - automatic once zone is active.
- SSL mode Full (strict) not applicable to Workers origins (Workers are the origin).
- HSTS enabled after verifying all subdomains serve HTTPS (start max-age 1 day, then 6 months).
- Minimum TLS 1.2.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/DOMAIN_AND_DNS.md](DOMAIN_AND_DNS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
