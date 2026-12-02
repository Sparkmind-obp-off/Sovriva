# Incident Response

| Field | Value |
|---|---|
| Document ID | ZOV-16-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Phase | Actions |
|---|---|
| Detect | Error spikes, quota alerts, customer reports, audit anomalies |
| Triage (severity S1-S3) | S1: data breach, payment errors, site down; S2: degraded ordering; S3: minor |
| Contain | Kill switch providers, disable writes (maintenance flag), rollback Worker version, rotate secrets |
| Eradicate & recover | Fix, redeploy (owner), restore from backup if needed |
| Notify | Customers/regulator per UU PDP for personal-data breaches (timeline per legal review) |
| Post-incident | Blameless review within 5 days; actions tracked |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-015 | [JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [20_OPERATIONS/INCIDENT_OPERATIONS.md](../20_OPERATIONS/INCIDENT_OPERATIONS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
