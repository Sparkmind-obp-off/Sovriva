# Edge Cases

| Field | Value |
|---|---|
| Document ID | ZOV-05-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Scenario | Expected behaviour | FR |
|---|---|---|---|
| EC-01 | Two approvers decide the same approval concurrently | First write wins via conditional UPDATE ... WHERE status='pending'; second gets 409 | FR-016 |
| EC-02 | Supplier price changes between approval and publication | Readiness gate re-reads offer; stale/changed -> re-approval needed | FR-017 |
| EC-03 | Agent run resumed after 7 days | Resume node re-reads offers/prices before side effects (SRC-009 guidance) | FR-016 |
| EC-04 | Customer double-clicks 'Place order' | Same Idempotency-Key -> one order | FR-032 |
| EC-05 | Webhook arrives before order commit is visible | Retry-safe: provider retries; handler returns 404 -> provider re-sends; or store pending event | FR-033 |
| EC-06 | Webhook replayed | Idempotent by provider event id; no duplicate status change | FR-033 |
| EC-07 | D1 daily read limit reached (Free plan) | Queries fail until 00:00 UTC; storefront serves cached responses + maintenance notice | NFR-006 |
| EC-08 | Provider returns prompt-injection text | Treated as data; never executed as instructions; flagged | FR-009 |
| EC-09 | Category deactivated with published products | Products hidden from storefront; ops warning | FR-005 |
| EC-10 | Member suspended while holding pending approvals | Approvals remain pending, reassigned to owner queue | FR-003 |
| EC-11 | Variant out of stock after payment | Order flagged exception; operator contacts customer; refund requires approval | FR-025 |
| EC-12 | Clerk outage | Ops unavailable (fail closed); storefront browsing unaffected | FR-001 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md](ERROR_AND_RECOVERY_REQUIREMENTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
