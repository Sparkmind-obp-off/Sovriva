"""LangGraph workflow engine for ZOVRENA (single orchestration engine).

- Every workflow is a LangGraph ``StateGraph`` executed with ``ainvoke`` only
  (sync ``invoke`` cannot run inside Python Workers: no threads).
- Nodes are deterministic for money, scores, permissions and rules. Language
  output uses LangChain ``PromptTemplate`` (TemplateModel). No paid LLM is
  called: the LLM provider is mock/disabled by default (Rp0 policy).
- Each node execution is captured as a checkpoint (step, node, state snapshot)
  and persisted by the caller together with the run record and audit event.
- Workflows never perform consequential side effects; they return results and
  flag ``approval_required``. The application persists results atomically.
- Tools are permission-scoped per workflow; calling an undeclared tool fails.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable

# LangGraph / LangChain are imported lazily (inside run_workflow / TemplateModel.render)
# so that storefront, auth and ops routes never pay the import cost (~3-4 s cold in Pyodide).

from ..commerce.pricing import calculate_unit_economics
from ..commerce.scoring import ProductScoreInput, score_product
from ..commerce.suppliers import score_supplier
from .text import render as render_text

ENGINE = "langgraph"
NodeFn = Callable[[dict, "Deps"], Awaitable[dict]]


class WorkflowInputError(ValueError):
    """Input failed schema validation."""


class ToolPermissionError(PermissionError):
    """A node tried to use a tool its workflow does not declare."""


@dataclass
class Deps:
    """Capabilities injected into nodes. ``tools`` maps tool name -> async callable."""
    allowed_tools: frozenset[str]
    tools: dict[str, Callable[..., Awaitable[Any]]]
    settings: dict
    used: list = field(default_factory=list)

    async def tool(self, name: str, *args, **kwargs):
        if name not in self.allowed_tools:
            raise ToolPermissionError(f"tool_not_permitted:{name}")
        started = time.time()
        try:
            result = await self.tools[name](*args, **kwargs)
            self.used.append({"tool": name, "ok": True, "ms": round((time.time() - started) * 1000)})
            return result
        except Exception:
            self.used.append({"tool": name, "ok": False, "ms": round((time.time() - started) * 1000)})
            raise


@dataclass(frozen=True)
class Workflow:
    id: str
    name: str
    purpose: str
    capabilities: tuple[str, ...]
    input_schema: dict
    output_fields: tuple[str, ...]
    tools: tuple[str, ...]
    approval_policy: str
    nodes: tuple[tuple[str, NodeFn], ...]

    def describe(self) -> dict:
        return {"id": self.id, "name": self.name, "purpose": self.purpose, "capabilities": list(self.capabilities),
                "input_schema": self.input_schema, "output_fields": list(self.output_fields),
                "tools": list(self.tools), "approval_policy": self.approval_policy,
                "nodes": [n for n, _ in self.nodes], "engine": ENGINE, "llm_provider": "template (mock, Rp0)"}


# ----------------------------------------------------------------- templating
class TemplateModel:
    """Deterministic narrative rendering (no LLM call, no LangChain prompt layer).

    Output is byte-identical to the previous ``PromptTemplate.from_template(t).format``
    for our templates (verified in tests/test_text_render.py).
    """

    def render(self, template: str, **variables) -> str:
        return render_text(template, **variables)


MODEL = TemplateModel()


def _rp(minor: int | None) -> str:
    if minor is None:
        return "-"
    return "Rp" + f"{minor // 100:,}".replace(",", ".")


# ------------------------------------------------------------- input helpers
def _req_text(data: dict, key: str, max_len: int = 200) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > max_len:
        raise WorkflowInputError(f"{key}_required")
    return value.strip()


def _opt_int(data: dict, key: str, minimum: int = 0, maximum: int = 10**12) -> int | None:
    value = data.get(key)
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or not minimum <= value <= maximum:
        raise WorkflowInputError(f"{key}_invalid")
    return value


def _rating(data: dict, key: str) -> int:
    value = data.get(key, 50)
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 100:
        raise WorkflowInputError(f"{key}_invalid")
    return value


# ======================================================= product_research (A)
def _opt_text(data: dict, key: str, max_len: int) -> str:
    value = data.get(key)
    if value is None:
        return ""
    if not isinstance(value, str):
        raise WorkflowInputError(f"{key}_invalid")
    return value.strip()[:max_len]


def _evidence(data: dict) -> list:
    evidence = data.get("evidence") or []
    if not isinstance(evidence, list) or len(evidence) > 20:
        raise WorkflowInputError("evidence_invalid")
    for item in evidence:
        if not isinstance(item, dict) or not isinstance(item.get("note", ""), (str, type(None))):
            raise WorkflowInputError("evidence_invalid")
    return evidence


async def pr_validate(state: dict, deps: Deps) -> dict:
    data = state["input"]
    supplier_id = data.get("supplier_id")
    if supplier_id is not None and not isinstance(supplier_id, str):
        raise WorkflowInputError("supplier_id_invalid")
    ratings = data.get("ratings") or {}
    if not isinstance(ratings, dict):
        raise WorkflowInputError("ratings_invalid")
    title = _req_text(data, "title")
    clean = {
        "title": title,
        "keyword": _opt_text(data, "keyword", 120) or title[:120],
        "category": _opt_text(data, "category", 100),
        "target_price_minor": _opt_int(data, "target_price_minor", 1),
        "supplier_cost_minor": _opt_int(data, "supplier_cost_minor"),
        "shipping_cost_minor": _opt_int(data, "shipping_cost_minor") or 0,
        "supplier_id": supplier_id or None,
        "ratings": {k: _rating(ratings, k) for k in
                    ("demand_signal", "competition_pressure", "margin_potential", "shipping_risk", "return_risk")},
        "compliance_flags": _opt_int(data, "compliance_flags", 0, 50) or 0,
        "evidence": _evidence(data),
    }
    return {"clean": clean}


async def pr_collect_evidence(state: dict, deps: Deps) -> dict:
    """Operator-supplied sources are 'verified evidence candidates'; provider output is hypothesis."""
    verified, rejected = [], []
    for item in state["clean"]["evidence"]:
        url = (item or {}).get("url") if isinstance(item, dict) else None
        note = ((item or {}).get("note") or "")[:500] if isinstance(item, dict) else ""
        if isinstance(url, str) and url.startswith("https://") and len(url) <= 500 and " " not in url:
            verified.append({"source_url": url, "note": note, "type": "operator_supplied",
                             "verification": "source provided by operator; content not machine-verified"})
        else:
            rejected.append({"value": str(url)[:120], "reason": "https_url_required"})
    search = await deps.tool("web_search", state["clean"]["keyword"])
    hypotheses = [{"statement": h, "source": search["provider_id"], "mode": search["mode"],
                   "label": "HYPOTHESIS - not evidence"} for h in search["hypotheses"]]
    return {"verified_evidence": verified, "rejected_evidence": rejected, "hypotheses": hypotheses}


async def pr_score(state: dict, deps: Deps) -> dict:
    c = state["clean"]
    result = score_product(ProductScoreInput(**c["ratings"], unresolved_compliance_flags=c["compliance_flags"]))
    return {"score": {"total": str(result.score), "recommendation": result.recommendation,
                      "criteria": [{"name": x.name, "score": x.score, "explanation": x.explanation}
                                   for x in result.criteria]}}


async def pr_margin(state: dict, deps: Deps) -> dict:
    c, s = state["clean"], deps.settings
    if c["target_price_minor"] is None or c["supplier_cost_minor"] is None:
        return {"margin": {"available": False, "reason": "target_price_and_supplier_cost_required"}}
    economics = calculate_unit_economics(
        selling_price_minor=c["target_price_minor"], supplier_cost_minor=c["supplier_cost_minor"],
        shipping_cost_minor=c["shipping_cost_minor"], marketplace_fee_bps=s["marketplace_fee_bps"],
        payment_fee_bps=s["payment_fee_bps"], return_reserve_bps=s["return_reserve_bps"])
    economics["available"] = True
    economics["meets_floor"] = (economics["contribution_margin_bps"] or 0) >= s["margin_floor_bps"]
    economics["floor_bps"] = s["margin_floor_bps"]
    return {"margin": economics}


async def pr_supplier(state: dict, deps: Deps) -> dict:
    supplier_id = state["clean"]["supplier_id"]
    if not supplier_id:
        return {"supplier": {"status": "not_selected"}}
    supplier = await deps.tool("supplier_read", supplier_id)
    if not supplier:
        return {"supplier": {"status": "not_found"}}
    return {"supplier": {"status": supplier["status"], "name": supplier["name"],
                         "reliability_score": supplier.get("reliability_score"),
                         "approved": supplier["status"] == "approved"}}


async def pr_recommend(state: dict, deps: Deps) -> dict:
    score = float(state["score"]["total"])
    margin = state["margin"]
    blockers = []
    if state["clean"]["compliance_flags"]:
        blockers.append("compliance_flags_unresolved")
    if len(state["verified_evidence"]) < 2:
        blockers.append("needs_at_least_2_verified_sources")
    if not margin.get("available"):
        blockers.append("margin_inputs_missing")
    elif not margin["meets_floor"]:
        blockers.append("margin_below_floor")
    if blockers or score < 50:
        decision = "reject" if score < 50 or "compliance_flags_unresolved" in blockers else "more_evidence"
    else:
        decision = "approve_candidate" if score >= 70 else "more_evidence"
    narrative = MODEL.render(
        "Riset '{title}': skor {score}/100, margin kontribusi {margin}. Bukti terverifikasi: {ev} sumber; "
        "hipotesis (belum bukti): {hy}. Rekomendasi: {decision}. Hambatan: {blockers}. "
        "Keputusan akhir tetap pada manusia.",
        title=state["clean"]["title"], score=state["score"]["total"],
        margin=(f"{margin['contribution_margin_bps'] / 100:.2f}%" if margin.get("available") else "belum dihitung"),
        ev=len(state["verified_evidence"]), hy=len(state["hypotheses"]), decision=decision,
        blockers=", ".join(blockers) or "tidak ada")
    return {"recommendation": {"decision": decision, "blockers": blockers, "narrative": narrative},
            "approval_required": True}


# ================================================== listing_preparation
BANNED_CLAIMS = ("terbaik", "nomor 1", "no.1", "100%", "bpom", "sni", "halal", "original", "garansi resmi", "dijamin")


async def lp_load(state: dict, deps: Deps) -> dict:
    pid = state["input"].get("product_id")
    if not isinstance(pid, str) or not pid:
        raise WorkflowInputError("product_id_required")
    product = await deps.tool("catalog_read", pid)
    if not product:
        raise WorkflowInputError("product_not_found")
    return {"product": product}


async def lp_draft(state: dict, deps: Deps) -> dict:
    p = state["product"]
    attrs = p.get("attributes") or {}
    bullets = [f"{k}: {v}" for k, v in list(attrs.items())[:6]]
    title = MODEL.render("{title}", title=p["title"])[:120]
    description = MODEL.render(
        "{title}. {short}\n\nSpesifikasi:\n{bullets}\n\nPengiriman: {shipping}",
        title=p["title"], short=p.get("short_description") or "",
        bullets="\n".join(f"- {b}" for b in bullets) or "- (lengkapi atribut produk)",
        shipping=p.get("shipping_info") or "Informasi pengiriman akan dikonfirmasi.")
    return {"draft": {"title": title, "description": description, "bullets": bullets}}


async def lp_claim_check(state: dict, deps: Deps) -> dict:
    text = (state["draft"]["title"] + " " + state["draft"]["description"]).lower()
    facts = " ".join(f"{k} {v}" for k, v in (state["product"].get("attributes") or {}).items()).lower()
    flagged = [c for c in BANNED_CLAIMS if c in text and c not in facts]
    return {"claim_check": {"unverified_claims": flagged, "passed": not flagged}}


async def lp_readiness(state: dict, deps: Deps) -> dict:
    readiness = await deps.tool("readiness_read", state["product"]["id"])
    return {"readiness": readiness, "approval_required": True}


# ================================================== supplier_evaluation
async def se_load(state: dict, deps: Deps) -> dict:
    sid = state["input"].get("supplier_id")
    if not isinstance(sid, str) or not sid:
        raise WorkflowInputError("supplier_id_required")
    supplier = await deps.tool("supplier_read", sid)
    if not supplier:
        raise WorkflowInputError("supplier_not_found")
    return {"supplier": {"id": supplier["id"], "name": supplier["name"], "status": supplier["status"]}}


async def se_score(state: dict, deps: Deps) -> dict:
    try:
        result = score_supplier(state["input"].get("checklist") or {})
    except ValueError as exc:
        raise WorkflowInputError(str(exc)) from exc
    narrative = MODEL.render("Supplier {name}: skor {score}/100; {verdict}. Item wajib belum terpenuhi: {missing}.",
                             name=state["supplier"]["name"], score=result["score"],
                             verdict="memenuhi syarat untuk keputusan manusia" if result["qualified"] else "belum memenuhi syarat",
                             missing=", ".join(result["missing_mandatory"]) or "tidak ada")
    return {"evaluation": {**result, "narrative": narrative}, "approval_required": result["qualified"]}


# ================================================== order_exception_analysis
async def oe_collect(state: dict, deps: Deps) -> dict:
    return {"orders": await deps.tool("orders_read")}


async def oe_rules(state: dict, deps: Deps) -> dict:
    now = time.time()
    exceptions = []
    for o in state["orders"]:
        age_h = (now - o["created_ts"]) / 3600
        if o["status"] == "pending_payment" and age_h > 48:
            exceptions.append({"order_id": o["id"], "code": "payment_overdue", "action": "Hubungi pelanggan atau batalkan pesanan."})
        if o["status"] == "paid" and (o.get("fulfillment_status") in (None, "unassigned")) and age_h > 24:
            exceptions.append({"order_id": o["id"], "code": "fulfillment_unassigned", "action": "Tetapkan supplier."})
        if o["status"] == "shipped" and not o.get("tracking_number"):
            exceptions.append({"order_id": o["id"], "code": "missing_tracking", "action": "Isi nomor resi."})
        if o.get("fulfillment_status") == "exception":
            exceptions.append({"order_id": o["id"], "code": "fulfillment_exception", "action": "Tindak lanjuti dengan supplier/kurir."})
    return {"exceptions": exceptions, "checked_orders": len(state["orders"])}


# ================================================== support_reply_draft
async def sr_load(state: dict, deps: Deps) -> dict:
    oid = state["input"].get("order_id")
    question = state["input"].get("question")
    if not isinstance(oid, str) or not isinstance(question, str) or not question.strip():
        raise WorkflowInputError("order_id_and_question_required")
    order = await deps.tool("order_read", oid)
    if not order:
        raise WorkflowInputError("order_not_found")
    return {"order": order, "question": question.strip()[:1000]}


async def sr_draft(state: dict, deps: Deps) -> dict:
    o = state["order"]
    status_text = {"pending_payment": "menunggu pembayaran", "paid": "sudah dibayar dan sedang disiapkan",
                   "processing": "sedang diproses supplier", "shipped": "sudah dikirim", "delivered": "sudah diterima",
                   "completed": "selesai", "cancelled": "dibatalkan", "refunded": "sudah direfund"}.get(o["status"], o["status"])
    tracking = f" Nomor resi: {o['tracking_number']} ({o.get('courier') or 'kurir'})." if o.get("tracking_number") else ""
    reply = MODEL.render(
        "Halo, terima kasih sudah menghubungi ZOVRENA. Pesanan {number} saat ini {status}.{tracking} "
        "Kami akan membantu terkait pertanyaan Anda dan mengabari secepatnya.",
        number=o["order_number"], status=status_text, tracking=tracking)
    lowered = state["question"].lower()
    policy_flags = [w for w in ("refund", "uang kembali", "kompensasi") if w in lowered]
    return {"draft_reply": reply, "policy_flags": policy_flags,
            "note": "Draf saja - tidak dikirim otomatis. Refund wajib melalui persetujuan pemilik.",
            "approval_required": False}


# ================================================== performance_analysis
async def pa_collect(state: dict, deps: Deps) -> dict:
    return {"metrics": await deps.tool("metrics_read")}


async def pa_recommend(state: dict, deps: Deps) -> dict:
    m = state["metrics"]
    recs = []
    if m["products_published"] == 0:
        recs.append("Belum ada produk terbit: selesaikan riset, kualifikasi supplier, dan persetujuan publikasi.")
    if m["stale_offers"]:
        recs.append(f"{m['stale_offers']} penawaran supplier kedaluwarsa (>{deps.settings['freshness_hours']} jam): perbarui harga/stok.")
    if m["pending_approvals"]:
        recs.append(f"{m['pending_approvals']} persetujuan menunggu keputusan.")
    if m["orders_pending_payment"]:
        recs.append(f"{m['orders_pending_payment']} pesanan menunggu pembayaran: konfirmasi pembayaran atau batalkan.")
    if m["orders_total"] == 0:
        recs.append("Belum ada data penjualan; metrik konversi dan margin realisasi belum tersedia.")
    return {"recommendations": recs or ["Tidak ada tindakan prioritas dari data saat ini."], "approval_required": False}


# ================================================== registry
WORKFLOWS: dict[str, Workflow] = {w.id: w for w in (
    Workflow("product_research", "Product Research & Opportunity",
             "Riset permintaan dan produk, skor peluang, margin, evaluasi supplier, rekomendasi untuk persetujuan manusia.",
             ("demand_discovery", "demand_intelligence", "product_research", "opportunity_scoring",
              "competitor_intelligence", "product_evaluation", "margin_analysis"),
             {"title": "string (wajib)", "keyword": "string", "category": "string",
              "target_price_minor": "int IDR", "supplier_cost_minor": "int IDR", "shipping_cost_minor": "int IDR",
              "supplier_id": "string", "ratings": "{demand_signal, competition_pressure, margin_potential, shipping_risk, return_risk} 0-100",
              "compliance_flags": "int", "evidence": "[{url: https://..., note}]"},
             ("verified_evidence", "hypotheses", "score", "margin", "supplier", "recommendation"),
             ("web_search", "supplier_read"),
             "Rekomendasi membuat approval 'research_recommendation'; produk kandidat hanya dibuat setelah disetujui owner/admin.",
             (("validate_input", pr_validate), ("collect_evidence", pr_collect_evidence), ("score_opportunity", pr_score),
              ("analyze_margin", pr_margin), ("evaluate_supplier", pr_supplier), ("recommend", pr_recommend))),
    Workflow("listing_preparation", "Listing Preparation & Publication Readiness",
             "Draf konten listing dari fakta produk, cek klaim tak terverifikasi, cek kesiapan publikasi.",
             ("product_listing_preparation", "publication_readiness"),
             {"product_id": "string (wajib)"}, ("draft", "claim_check", "readiness"),
             ("catalog_read", "readiness_read"),
             "Tidak menerbitkan apa pun; publikasi memerlukan permintaan publikasi + persetujuan owner.",
             (("load_product", lp_load), ("draft_listing", lp_draft), ("claim_check", lp_claim_check),
              ("readiness_check", lp_readiness))),
    Workflow("supplier_evaluation", "Supplier Evaluation",
             "Skor checklist kualifikasi supplier secara deterministik.",
             ("supplier_discovery", "supplier_evaluation"),
             {"supplier_id": "string (wajib)", "checklist": "{identity_verified, sample_quality_ok, shipping_test_ok, return_terms_ok, price_stable, responsive, packaging_ok}: bool"},
             ("evaluation",), ("supplier_read",),
             "Status supplier 'approved' hanya dapat ditetapkan owner/admin.",
             (("load_supplier", se_load), ("score_checklist", se_score))),
    Workflow("order_exception_analysis", "Order Exception Analysis",
             "Deteksi pengecualian pesanan dan fulfillment berdasarkan aturan.",
             ("commerce_operations_assistance", "order_exception_analysis"),
             {}, ("exceptions", "checked_orders"), ("orders_read",),
             "Hanya rekomendasi; operator mengeksekusi.",
             (("collect_orders", oe_collect), ("apply_rules", oe_rules))),
    Workflow("support_reply_draft", "Customer Support Assistance",
             "Draf balasan dukungan pelanggan dari status pesanan.",
             ("customer_support_assistance",),
             {"order_id": "string (wajib)", "question": "string (wajib)"}, ("draft_reply", "policy_flags"),
             ("order_read",), "Draf tidak pernah dikirim otomatis.",
             (("load_order", sr_load), ("draft_reply", sr_draft))),
    Workflow("performance_analysis", "Performance Analysis & Optimization",
             "Agregasi metrik bisnis dan rekomendasi optimasi.",
             ("performance_analysis", "business_optimization"),
             {}, ("metrics", "recommendations"), ("metrics_read",),
             "Hanya rekomendasi untuk keputusan manusia.",
             (("collect_metrics", pa_collect), ("recommend", pa_recommend))),
)}


def _snapshot(state: dict) -> dict:
    return {k: v for k, v in state.items() if k not in ("orders",)}


class _NodeFailure(Exception):
    """Unexpected node failure. Raised through LangGraph so the failed node stays pending
    in the checkpoint (resumable when a durable checkpointer is attached)."""

    def __init__(self, node: str):
        super().__init__(node)
        self.node = node


def _build_graph(workflow: Workflow, wrap):
    from langgraph.graph import END, START, StateGraph

    graph = StateGraph(dict)
    names = [n for n, _ in workflow.nodes]
    for name, fn in workflow.nodes:
        graph.add_node(name, wrap(name, fn))
    graph.add_edge(START, names[0])
    for current, nxt in zip(names, names[1:] + [END]):
        if nxt is END:
            graph.add_edge(current, END)
        else:
            graph.add_conditional_edges(current, (lambda target: lambda s: END if s.get("_error") else target)(nxt), [nxt, END])
    return graph


async def run_workflow(workflow_id: str, payload: dict | None, deps: Deps, *, saver=None, thread_id: str | None = None,
                       resume: bool = False, interrupt_before: list[str] | None = None, step_offset: int = 0) -> dict:
    """Execute a workflow via LangGraph.

    Ephemeral mode (no ``saver``): identical behaviour to the original engine.
    Durable mode (``saver`` = ``D1CheckpointSaver``, ``thread_id`` required): LangGraph's native
    checkpointer records state after every super-step. ``resume=True`` continues the stored
    thread from its pending node(s) (``payload`` is ignored). ``interrupt_before`` pauses before
    the named nodes (status ``interrupted``). The caller persists ``saver.flush_statements``.

    Returns {status, output, checkpoints, error, tools, duration_ms, approval_required, state,
    resumable, next}. ``checkpoints`` are application-level node snapshots of THIS invocation.
    """
    workflow = WORKFLOWS.get(workflow_id)
    if workflow is None:
        raise KeyError(workflow_id)
    durable = saver is not None
    if (resume or interrupt_before) and not durable:
        raise ValueError("resume_and_interrupt_require_checkpointer")
    if durable and not (isinstance(thread_id, str) and thread_id):
        raise ValueError("thread_id_required")
    if interrupt_before and not set(interrupt_before) <= {n for n, _ in workflow.nodes}:
        raise ValueError("unknown_interrupt_node")
    if not resume and not isinstance(payload, dict):
        raise WorkflowInputError("input_object_required")

    checkpoints: list[dict] = []
    last_state: dict = {"input": payload} if not resume else {}
    started = time.time()

    def record(name: str, status: str, state: dict) -> None:
        checkpoints.append({"step": step_offset + len(checkpoints) + 1, "node": name, "status": status, "state": state})

    def wrap(name: str, fn: NodeFn):
        async def node(state: dict) -> dict:
            nonlocal last_state
            if state.get("_error"):
                return state
            try:
                update = await fn(state, deps)
            except (WorkflowInputError, ToolPermissionError) as exc:  # terminal: never resumable
                record(name, "error", {"error": str(exc)})
                last_state = {**state, "_error": str(exc)}
                return last_state
            except Exception as exc:  # unexpected: recorded (type only), node stays pending
                record(name, "error", {"error": f"{type(exc).__name__}"})
                last_state = state
                raise _NodeFailure(name) from exc
            new_state = {**state, **update}
            record(name, "ok", _snapshot({k: v for k, v in new_state.items() if k != "input"}))
            last_state = new_state
            return new_state
        return node

    graph = _build_graph(workflow, wrap)
    config = None
    if durable:
        config = {"configurable": {"thread_id": thread_id}, "metadata": {"workflow_id": workflow_id}}
        app = graph.compile(checkpointer=saver, interrupt_before=interrupt_before or None)
    else:
        app = graph.compile()

    if resume:
        from .checkpoint import CheckpointNotFound, NothingToResume

        if not await saver.hydrate(thread_id) or saver.workflow_of(thread_id) != workflow_id:
            raise CheckpointNotFound(thread_id)
        snapshot = await app.aget_state(config)
        if not snapshot.next:
            raise NothingToResume(thread_id)
        last_state = dict(snapshot.values or {})

    failed_node = None
    try:
        final = await app.ainvoke(None if resume else {"input": payload}, config)
    except _NodeFailure as exc:
        failed_node, final = exc.node, last_state

    pending: list[str] = []
    if durable:
        snapshot = await app.aget_state(config)
        pending = list(snapshot.next or ())
        if failed_node is None:
            final = dict(snapshot.values or final or {})

    output = {k: final.get(k) for k in workflow.output_fields if k in final}
    error = f"node_failed:{failed_node}" if failed_node else final.get("_error")
    if error:
        status = "failed"
    elif pending:
        status = "interrupted"
    else:
        status = "awaiting_approval" if final.get("approval_required") else "completed"
    resumable = durable and bool(pending) and (failed_node is not None or status == "interrupted")
    return {"status": status, "output": output, "checkpoints": checkpoints, "error": error,
            "tools": deps.used, "duration_ms": round((time.time() - started) * 1000),
            "approval_required": bool(final.get("approval_required")) and not error and not pending,
            "state": final, "resumable": resumable, "next": pending if resumable else []}
