# Data Retention

| Field | Value |
|---|---|
| Document ID | ZOV-10-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Data | Retention (proposal) | Deletion method | Legal check needed |
|---|---|---|---|
| Orders & payment references | 10 years (accounting assumption) | Archive export | Yes |
| Customer profile | Until deletion request or 3 years inactivity | Anonymize (keep order financials) | Yes (UU PDP) |
| Support tickets | 3 years | Delete/anonymize | Yes |
| Audit events | 5 years | Archive export | Yes |
| Agent checkpoints | 30 days after run end | delete_thread | No |
| Research evidence | 24 months | Delete | No |
| Raw analytics events | 90 days | Delete after aggregation | No |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-015 | [JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [16_SECURITY_GOVERNANCE/DATA_PRIVACY.md](../16_SECURITY_GOVERNANCE/DATA_PRIVACY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
