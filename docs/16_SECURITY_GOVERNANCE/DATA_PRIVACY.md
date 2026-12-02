# Data Privacy (UU PDP)

| Field | Value |
|---|---|
| Document ID | ZOV-16-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Data Governance Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Not legal advice; legal review required before Pilot.

| Principle | Implementation |
|---|---|
| Lawful basis & purpose | Order fulfilment (contract) for contact/address; separate consent for marketing |
| Minimization | Collect name, phone, email, address only; no ID numbers |
| Transparency | Privacy notice (Bahasa Indonesia) at checkout and footer |
| Data subject rights | Access, correction, deletion request via account/support (FR-035); response SLA per law (to be confirmed) |
| Security | Encryption of phone/address fields, access masking, audit of reveals |
| Breach notification | Incident process includes regulatory/customer notification timelines (secondary sources cite 3x24 h - verify) |
| Processors | Cloudflare, Clerk, payment gateway: review DPAs/terms before Pilot |
| Cross-border transfer | Cloudflare global network: assess transfer requirements in legal review |
| No PII to LLM/research providers | Enforced in WF-05 by redaction (only order status/items, first name) |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-015 | [JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/DATA_RETENTION.md](../10_DATA_ARCHITECTURE/DATA_RETENTION.md)
- [16_SECURITY_GOVERNANCE/INCIDENT_RESPONSE.md](INCIDENT_RESPONSE.md)

## Related requirements

FR-035

## Open questions

- Is a Data Protection Officer required for ZOVRENA's processing scale?
