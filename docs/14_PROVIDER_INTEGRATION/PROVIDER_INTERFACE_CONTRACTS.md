# Provider Interface Contracts

| Field | Value |
|---|---|
| Document ID | ZOV-14-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Existing (VERIFIED in `src/zovrena/providers/contracts.py`)
```python
class Capability(StrEnum): WEB_SEARCH, WEB_EXTRACTION, BROWSER_AUTOMATION
class ProviderMode(StrEnum): MOCK, LIVE
@dataclass(frozen=True) class ProviderPolicy:  # enabled=False, mode=MOCK, timeout 1-60, retries 0-3, daily_request_limit>=0
@dataclass(frozen=True) class ProviderResult: provider_id, capability, items, source_count, mode
class ProviderAdapter(Protocol): async def execute(self, query: str) -> ProviderResult
```

## Proposed extensions
```python
@dataclass(frozen=True)
class ProviderCall:
    correlation_id: str; workspace_id: str; run_id: str | None
    query: str; max_results: int = 10; max_bytes: int = 200_000

@dataclass(frozen=True)
class NormalizedItem:
    source_url: str; title: str; excerpt: str; retrieved_at: str; raw_hash: str

class PaymentPort(Protocol):
    async def create_payment(self, order_id: str, amount_minor: int, method: str, idempotency_key: str) -> PaymentIntent: ...
    async def verify_webhook(self, headers: Mapping[str,str], body: bytes) -> PaymentEvent: ...
    async def refund(self, payment_ref: str, amount_minor: int, approval_id: str) -> RefundResult: ...  # requires approval_id

class NotificationPort(Protocol):
    async def send(self, template_id: str, to: str, variables: dict, consent_ref: str) -> None: ...
```
Every adapter: explicit timeout, bounded response size, retry budget, redacted errors, usage metering, kill-switch check before each call.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [13_LANGCHAIN/PROVIDER_ADAPTERS.md](../13_LANGCHAIN/PROVIDER_ADAPTERS.md)

## Related requirements

FR-021, FR-033

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
