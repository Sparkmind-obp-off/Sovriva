"""Deterministic mock product-research workflow.

This is the domain contract and testable first slice. LangGraph wiring is added only
after exact dependency compatibility is verified in Cloudflare Python Workers.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class ProductCandidate:
    title: str
    category: str
    supplier_cost: Decimal
    shipping_cost: Decimal
    evidence_urls: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class ProductResearchResult:
    normalized_title: str
    category: str
    estimated_landed_cost: Decimal
    evidence_count: int
    status: str
    next_action: str


def run_mock_product_research(candidate: ProductCandidate) -> ProductResearchResult:
    title = " ".join(candidate.title.split())
    category = " ".join(candidate.category.split()).casefold()
    if not title or not category:
        raise ValueError("title and category are required")
    if candidate.supplier_cost < 0 or candidate.shipping_cost < 0:
        raise ValueError("cost values cannot be negative")
    evidence = tuple(url for url in candidate.evidence_urls if url.startswith(("https://", "http://")))
    landed = (candidate.supplier_cost + candidate.shipping_cost).quantize(Decimal("0.01"))
    status = "needs_evidence" if not evidence else "draft_ready_for_human_review"
    return ProductResearchResult(
        normalized_title=title,
        category=category,
        estimated_landed_cost=landed,
        evidence_count=len(evidence),
        status=status,
        next_action="collect_public_evidence" if not evidence else "human_review",
    )
