# Glossary

| Field | Value |
|---|---|
| Document ID | ZOV-00-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Technical Writer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Term | Definition |
|---|---|
| PFO | Profitable Fulfilled Order - delivered, not refunded in window, positive contribution (North Star) |
| Contribution margin | Price minus variable costs (supplier, shipping, platform fee, payment fee, other, return reserve) |
| Supplier-fulfilled | Supplier ships directly to ZOVRENA's customer under ZOVRENA's order |
| Dropshipping | Selling without holding stock; supplier ships (often via marketplace agents) |
| Offer freshness | Age of supplier price/stock data; stale after the configured window (default 72 h) |
| Workspace | Tenant boundary for all business data |
| Approval | Recorded human decision for a sensitive action |
| Agent run | One execution of a LangGraph workflow, identified by thread_id |
| Checkpoint | Persisted LangGraph state enabling resume |
| Interrupt | LangGraph pause awaiting human input (interrupt()) |
| Mock mode | Providers replaced by deterministic fixtures; no external calls |
| Kill switch | Immediate disable of a provider or all agents |
| Minor units | Integer money representation (amount_minor) |
| PMSE | Perdagangan Melalui Sistem Elektronik (electronic-system trade) |
| UU PDP | Undang-Undang No. 27/2022 Pelindungan Data Pribadi |
| QRIS | Indonesian standard QR payment |
| VA | Virtual account bank transfer |
| AWB | Air waybill / courier tracking number |
| BYOK | Bring your own key - deployment to the owner's own Cloudflare account |
| Pyodide / PyEmscripten | Python compiled to WebAssembly used by Python Workers / packaging platform (PEP 783) |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [00_FOUNDATION/DOCUMENTATION_STANDARDS.md](DOCUMENTATION_STANDARDS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
