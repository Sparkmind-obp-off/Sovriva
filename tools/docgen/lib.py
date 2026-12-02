"""Tiny documentation generator for the ZOVRENA Master Documentation System.

Every document gets a uniform traceability header/footer. Content lives in the
section modules; shared structured data lives in data_*.py so that requirement,
screen, API, entity, workflow and test identifiers stay consistent.
"""
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs"))
DATE = "2026-12-02"
REGISTRY = []
_counters = {}

SOURCES = {
    "SRC-001": ("Cloudflare Docs - Python Workers", "https://developers.cloudflare.com/workers/languages/python/", "VERIFIED", "Python Workers first-class runtime; bindings support."),
    "SRC-002": ("Cloudflare Docs - Python packages", "https://developers.cloudflare.com/workers/languages/python/packages/", "VERIFIED", "Pure-Python, PyEmscripten (PEP 783) and Pyodide packages supported; WebAssembly package support is 'still in early stages'; pywrangler dev/deploy."),
    "SRC-003": ("Cloudflare Blog - Python Workers are now generally available", "https://blog.cloudflare.com/python-workers-ga/", "VERIFIED", "Python Workers GA (Sep 2026); ASGI/WSGI connectors; langchain/openai run natively; Pythonic bindings; Hyperdrive sockets."),
    "SRC-004": ("Cloudflare Docs - Workers limits", "https://developers.cloudflare.com/workers/platform/limits/", "VERIFIED", "Free: 100,000 requests/day, 10 ms CPU/request, 128 MB memory, 50 subrequests, 64 MiB size, 1 s startup, 5 cron triggers."),
    "SRC-005": ("Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)", "https://developers.cloudflare.com/d1/platform/limits/", "PARTIALLY VERIFIED", "Free: 500 MB/database, 5 GB/account, 10 databases, 5M rows read/day, 100k rows written/day; queries fail when daily limits are exceeded (from official-page search snippets; full page not fetched)."),
    "SRC-006": ("Cloudflare Docs - R2 pricing", "https://developers.cloudflare.com/r2/pricing/", "VERIFIED", "Free monthly: 10 GB-month storage, 1M Class A, 10M Class B operations; egress free."),
    "SRC-007": ("GitHub - cloudflare/langchain-cloudflare", "https://github.com/cloudflare/langchain-cloudflare", "VERIFIED", "Publishes langchain-cloudflare, langgraph-checkpoint-cloudflare-d1, langmem-cloudflare-vectorize (MIT)."),
    "SRC-008": ("GitHub - langgraph-checkpoint-cloudflare-d1 README", "https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1", "VERIFIED", "WorkerCloudflareD1Saver via env.DB ([worker] extra, v0.1.6); only graph.ainvoke/astream work inside Workers; graph.invoke fails (no threads)."),
    "SRC-009": ("LangChain Docs - LangGraph interrupts", "https://docs.langchain.com/oss/python/langgraph/interrupts", "VERIFIED", "interrupt() requires checkpointer + thread_id; node restarts from the beginning on resume; side effects before interrupt must be idempotent; re-read external state after long pauses; typed response_schema."),
    "SRC-010": ("Google Indonesia Blog - e-Conomy SEA 2024", "https://blog.google/intl/id-id/e-conomy-sea-2024-perekonomian-digital-indonesia-akan-mencapai-gmv-90-miliar-pada-tahun-2024/", "VERIFIED", "Indonesia digital economy GMV US$90B in 2024 (+13%); e-commerce GMV US$65B (+11%); video commerce growth (published 2024-11-13; estimates by Google/Temasek/Bain)."),
    "SRC-011": ("BPS - Statistik E-Commerce 2024", "https://www.bps.go.id/id/publication/2025/11/28/647323224ecc656c2933571b/statistik-e-commerce-2024.html", "PARTIALLY VERIFIED", "Publication exists (released 2025-11-28, revised 2025-12-02); covers business profile, workers, activity, transaction value. Figures not yet extracted from the PDF."),
    "SRC-012": ("Midtrans - Biaya", "https://midtrans.com/id/biaya", "VERIFIED", "Listed fees: VA IDR 4,000; QRIS 0.7%; GoPay 2%; ShopeePay 2%; DANA 1.5%; OVO 1.5%; cards 2.9% + IDR 2,000; minimarket IDR 5,000; Akulaku 1.7%; Kredivo 2%. Tax treatment and contract terms not verified."),
    "SRC-013": ("Xendit pricing (secondary sources only)", "https://www.xendit.co/id/biaya/", "NOT VERIFIED", "Only third-party snippets seen; official page not fetched."),
    "SRC-014": ("JDIH BPK - Permendag No. 31 Tahun 2023 (PMSE)", "https://peraturan.bpk.go.id/Details/265202/permendag-no-31-tahun-2023", "PARTIALLY VERIFIED", "Regulation title verified (licensing, advertising, supervision of electronic-system trade). USD 100 minimum FOB price for direct cross-border imports reported by news/Kemendag documents; clause text not reviewed."),
    "SRC-015": ("JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)", "https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022", "PARTIALLY VERIFIED", "Law exists; governs data-subject rights and controller/processor obligations. Full effectiveness 17 Oct 2024 (2-year transition) per secondary sources; implementing PP reported in 2026 but not verified."),
    "SRC-016": ("ZOVRENA repository (commit 6db89b6)", "https://github.com/Sparkmind-obp-off/zovrena", "VERIFIED", "Existing docs, Python Worker entry, domain modules, migration 0001, tests."),
    "SRC-017": ("Clerk Docs - Manual JWT verification", "https://clerk.com/docs/guides/sessions/manual-jwt-verification", "NOT VERIFIED", "Referenced by existing repository docs; not re-fetched in this phase."),
    "SRC-018": ("PEP 783 - Emscripten packaging", "https://peps.python.org/pep-0783/", "PARTIALLY VERIFIED", "Referenced by Cloudflare as the PyEmscripten platform standard; PEP text not reviewed."),
    "SRC-019": ("Owner-reported naming screening", "(owner statement, no URL)", "OWNER-REPORTED", "Owner reports zovrena.biz.id domain check and PDKI/WIPO searches with no conflict. Not legal clearance."),
    "SRC-020": ("Kemendag BK Perdagangan - Kinerja PMSE (search snippet)", "https://bkperdag.kemendag.go.id/", "NOT VERIFIED", "Snippet claims 2024 e-commerce transaction value Rp1,288.93T (+17.08%) from BPS survey; source document not opened."),
}

STATUS_DRAFT = "Draft - Proposed (not approved)"


def _rel(from_path, to_path):
    return os.path.relpath(to_path, os.path.dirname(from_path) or ".").replace(os.sep, "/")


def tbl(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("\n", " ").replace("|", "\\|") for c in r) + " |")
    return "\n".join(out)


def ul(items):
    return "\n".join("- " + i for i in items)


def ol(items):
    return "\n".join(f"{n}. {i}" for n, i in enumerate(items, 1))


def doc(path, title, owner, body, status=STATUS_DRAFT, sources=(), related=(), reqs=(),
        questions=(), approval="Pending owner review"):
    top = path.split("/")[0]
    prefix = top[:2] if top[:2].isdigit() else "MB"
    _counters[prefix] = _counters.get(prefix, 0) + 1
    did = f"ZOV-{prefix}-{_counters[prefix]:03d}"
    head = [f"# {title}", "",
            tbl(["Field", "Value"], [
                ["Document ID", did], ["Version", "1.0"], ["Status", status],
                ["Owner role", owner], ["Last updated", DATE], ["Approval status", approval],
            ]), "", "> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.", ""]
    foot = ["", "---", "", "## Source references", ""]
    if sources:
        foot.append(tbl(["ID", "Source", "Evidence"], [[s, f"[{SOURCES[s][0]}]({SOURCES[s][1]})" if SOURCES[s][1].startswith("http") else SOURCES[s][0], SOURCES[s][2]] for s in sources]))
        foot.append("")
        foot.append(f"Access date for all external sources: {DATE}. Full register: [SOURCE_AND_EVIDENCE_REGISTER]({_rel(path, '00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md')}).")
    else:
        foot.append("Internal reasoning and repository content only; no external claim is made.")
    foot += ["", "## Related documents", ""]
    foot.append(ul([f"[{r}]({_rel(path, r)})" for r in related]) if related else "- [ZOVRENA_MASTER_BLUEPRINT](" + _rel(path, "ZOVRENA_MASTER_BLUEPRINT.md") + ")")
    foot += ["", "## Related requirements", "", ", ".join(reqs) if reqs else "None directly; see the Traceability Matrix.", "",
             "## Open questions", ""]
    foot.append(ul(questions) if questions else "- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md")
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write("\n".join(head) + "\n" + body.strip() + "\n" + "\n".join(foot) + "\n")
    REGISTRY.append(dict(path=path, id=did, title=title, owner=owner, status=status,
                         related=list(related), reqs=list(reqs), questions=list(questions), sources=list(sources)))
    return did
