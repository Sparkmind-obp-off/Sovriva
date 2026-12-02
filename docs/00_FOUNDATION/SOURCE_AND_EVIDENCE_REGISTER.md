# Source and Evidence Register

| Field | Value |
|---|---|
| Document ID | ZOV-00-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Data Governance Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Confidence follows classification: VERIFIED = page opened and claim read; PARTIALLY VERIFIED = official page exists but only part of the claim read or derived from official snippet; NOT VERIFIED = secondary/snippet only.

| ID | Source | URL | Classification | Claim supported / limitation | Access date |
|---|---|---|---|---|---|
| SRC-001 | Cloudflare Docs - Python Workers | https://developers.cloudflare.com/workers/languages/python/ | VERIFIED | Python Workers first-class runtime; bindings support. | 2026-12-02 |
| SRC-002 | Cloudflare Docs - Python packages | https://developers.cloudflare.com/workers/languages/python/packages/ | VERIFIED | Pure-Python, PyEmscripten (PEP 783) and Pyodide packages supported; WebAssembly package support is 'still in early stages'; pywrangler dev/deploy. | 2026-12-02 |
| SRC-003 | Cloudflare Blog - Python Workers are now generally available | https://blog.cloudflare.com/python-workers-ga/ | VERIFIED | Python Workers GA (Sep 2026); ASGI/WSGI connectors; langchain/openai run natively; Pythonic bindings; Hyperdrive sockets. | 2026-12-02 |
| SRC-004 | Cloudflare Docs - Workers limits | https://developers.cloudflare.com/workers/platform/limits/ | VERIFIED | Free: 100,000 requests/day, 10 ms CPU/request, 128 MB memory, 50 subrequests, 64 MiB size, 1 s startup, 5 cron triggers. | 2026-12-02 |
| SRC-005 | Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01) | https://developers.cloudflare.com/d1/platform/limits/ | PARTIALLY VERIFIED | Free: 500 MB/database, 5 GB/account, 10 databases, 5M rows read/day, 100k rows written/day; queries fail when daily limits are exceeded (from official-page search snippets; full page not fetched). | 2026-12-02 |
| SRC-006 | Cloudflare Docs - R2 pricing | https://developers.cloudflare.com/r2/pricing/ | VERIFIED | Free monthly: 10 GB-month storage, 1M Class A, 10M Class B operations; egress free. | 2026-12-02 |
| SRC-007 | GitHub - cloudflare/langchain-cloudflare | https://github.com/cloudflare/langchain-cloudflare | VERIFIED | Publishes langchain-cloudflare, langgraph-checkpoint-cloudflare-d1, langmem-cloudflare-vectorize (MIT). | 2026-12-02 |
| SRC-008 | GitHub - langgraph-checkpoint-cloudflare-d1 README | https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1 | VERIFIED | WorkerCloudflareD1Saver via env.DB ([worker] extra, v0.1.6); only graph.ainvoke/astream work inside Workers; graph.invoke fails (no threads). | 2026-12-02 |
| SRC-009 | LangChain Docs - LangGraph interrupts | https://docs.langchain.com/oss/python/langgraph/interrupts | VERIFIED | interrupt() requires checkpointer + thread_id; node restarts from the beginning on resume; side effects before interrupt must be idempotent; re-read external state after long pauses; typed response_schema. | 2026-12-02 |
| SRC-010 | Google Indonesia Blog - e-Conomy SEA 2024 | https://blog.google/intl/id-id/e-conomy-sea-2024-perekonomian-digital-indonesia-akan-mencapai-gmv-90-miliar-pada-tahun-2024/ | VERIFIED | Indonesia digital economy GMV US$90B in 2024 (+13%); e-commerce GMV US$65B (+11%); video commerce growth (published 2024-11-13; estimates by Google/Temasek/Bain). | 2026-12-02 |
| SRC-011 | BPS - Statistik E-Commerce 2024 | https://www.bps.go.id/id/publication/2025/11/28/647323224ecc656c2933571b/statistik-e-commerce-2024.html | PARTIALLY VERIFIED | Publication exists (released 2025-11-28, revised 2025-12-02); covers business profile, workers, activity, transaction value. Figures not yet extracted from the PDF. | 2026-12-02 |
| SRC-012 | Midtrans - Biaya | https://midtrans.com/id/biaya | VERIFIED | Listed fees: VA IDR 4,000; QRIS 0.7%; GoPay 2%; ShopeePay 2%; DANA 1.5%; OVO 1.5%; cards 2.9% + IDR 2,000; minimarket IDR 5,000; Akulaku 1.7%; Kredivo 2%. Tax treatment and contract terms not verified. | 2026-12-02 |
| SRC-013 | Xendit pricing (secondary sources only) | https://www.xendit.co/id/biaya/ | NOT VERIFIED | Only third-party snippets seen; official page not fetched. | 2026-12-02 |
| SRC-014 | JDIH BPK - Permendag No. 31 Tahun 2023 (PMSE) | https://peraturan.bpk.go.id/Details/265202/permendag-no-31-tahun-2023 | PARTIALLY VERIFIED | Regulation title verified (licensing, advertising, supervision of electronic-system trade). USD 100 minimum FOB price for direct cross-border imports reported by news/Kemendag documents; clause text not reviewed. | 2026-12-02 |
| SRC-015 | JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi) | https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022 | PARTIALLY VERIFIED | Law exists; governs data-subject rights and controller/processor obligations. Full effectiveness 17 Oct 2024 (2-year transition) per secondary sources; implementing PP reported in 2026 but not verified. | 2026-12-02 |
| SRC-016 | ZOVRENA repository (commit 6db89b6) | https://github.com/Sparkmind-obp-off/zovrena | VERIFIED | Existing docs, Python Worker entry, domain modules, migration 0001, tests. | 2026-12-02 |
| SRC-017 | Clerk Docs - Manual JWT verification | https://clerk.com/docs/guides/sessions/manual-jwt-verification | NOT VERIFIED | Referenced by existing repository docs; not re-fetched in this phase. | 2026-12-02 |
| SRC-018 | PEP 783 - Emscripten packaging | https://peps.python.org/pep-0783/ | PARTIALLY VERIFIED | Referenced by Cloudflare as the PyEmscripten platform standard; PEP text not reviewed. | 2026-12-02 |
| SRC-019 | Owner-reported naming screening | (owner statement, no URL) | OWNER-REPORTED | Owner reports zovrena.biz.id domain check and PDKI/WIPO searches with no conflict. Not legal clearance. | 2026-12-02 |
| SRC-020 | Kemendag BK Perdagangan - Kinerja PMSE (search snippet) | https://bkperdag.kemendag.go.id/ | NOT VERIFIED | Snippet claims 2024 e-commerce transaction value Rp1,288.93T (+17.08%) from BPS survey; source document not opened. | 2026-12-02 |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-001 | [Cloudflare Docs - Python Workers](https://developers.cloudflare.com/workers/languages/python/) | VERIFIED |
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |
| SRC-010 | [Google Indonesia Blog - e-Conomy SEA 2024](https://blog.google/intl/id-id/e-conomy-sea-2024-perekonomian-digital-indonesia-akan-mencapai-gmv-90-miliar-pada-tahun-2024/) | VERIFIED |
| SRC-011 | [BPS - Statistik E-Commerce 2024](https://www.bps.go.id/id/publication/2025/11/28/647323224ecc656c2933571b/statistik-e-commerce-2024.html) | PARTIALLY VERIFIED |
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |
| SRC-013 | [Xendit pricing (secondary sources only)](https://www.xendit.co/id/biaya/) | NOT VERIFIED |
| SRC-014 | [JDIH BPK - Permendag No. 31 Tahun 2023 (PMSE)](https://peraturan.bpk.go.id/Details/265202/permendag-no-31-tahun-2023) | PARTIALLY VERIFIED |
| SRC-015 | [JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) | PARTIALLY VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |
| SRC-017 | [Clerk Docs - Manual JWT verification](https://clerk.com/docs/guides/sessions/manual-jwt-verification) | NOT VERIFIED |
| SRC-018 | [PEP 783 - Emscripten packaging](https://peps.python.org/pep-0783/) | PARTIALLY VERIFIED |
| SRC-019 | Owner-reported naming screening | OWNER-REPORTED |
| SRC-020 | [Kemendag BK Perdagangan - Kinerja PMSE (search snippet)](https://bkperdag.kemendag.go.id/) | NOT VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [03_MARKET_RESEARCH/RESEARCH_METHODOLOGY.md](../03_MARKET_RESEARCH/RESEARCH_METHODOLOGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
