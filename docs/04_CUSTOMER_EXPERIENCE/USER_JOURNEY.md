# Internal Operator Journey (13 stages)

| Field | Value |
|---|---|
| Document ID | ZOV-04-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
flowchart LR
  A[OJ-01 Login] --> B[OJ-02 Workspace] --> C[OJ-03 Config] --> D[OJ-04 Discovery] --> E[OJ-05 Evaluation]
  E --> F[OJ-06 Supplier qualification] --> G[OJ-07 Margin] --> H{OJ-08 Approval}
  H -->|approve| I[OJ-09 Publication] --> J[OJ-10 Orders] --> K[OJ-11 Fulfillment] --> L[OJ-12 Support] --> M[OJ-13 Analytics] --> D
  H -->|reject| D
```

| ID | Stage | User goal | User actions | System response | Touchpoints | Data | Pain points | Failure scenario | Recovery | Success criteria |
|---|---|---|---|---|---|---|---|---|---|---|
| OJ-01 | Login | Access ops securely | Signs in | Clerk sign-in; server verifies token; loads membership | SCR-O01 | User | Token expiry mid-task | 401 | Re-auth, preserve form draft locally | Dashboard shown |
| OJ-02 | Workspace setup | Create tenant | Completes onboarding | Creates workspace + owner membership + audit | SCR-O02, SCR-O03 | Workspace | - | Slug taken | Suggest alternative | Workspace active |
| OJ-03 | Business configuration | Set policies | Sets margin floor, freshness, SLA, providers | Validates, stores settings, audit | SCR-O24, SCR-O21 | Workspace, Provider | Unclear defaults | Invalid value | Inline validation | Policies saved |
| OJ-04 | Product discovery | Find candidates | Submits research request | Creates WF-01 run (mock providers by default) | SCR-O08 | ProductResearch, AgentRun | Waiting | Provider disabled/budget | Run halts with clear reason | Run completes |
| OJ-05 | Product evaluation | Judge candidate | Reviews evidence/score | Shows rubric breakdown, evidence provenance | SCR-O09, SCR-O16 | ResearchEvidence | Too much text | Low evidence | Recommend more evidence | Decision-ready |
| OJ-06 | Supplier qualification | Trust supplier | Completes checklist | WF-02 summary + score; approval request | SCR-O11, SCR-O12 | Supplier, SupplierQualification | Missing documents | Mandatory item missing | Stays under_review | Supplier approved |
| OJ-07 | Margin analysis | Ensure profit | Runs margin calculation | Deterministic margin; stale-input flag | SCR-O13 | Price, Cost | Unknown fees | Stale offer | Block approval | Margin >= floor |
| OJ-08 | Product approval | Decide | Approves/rejects with note | Resumes WF-01 thread; audit | SCR-O17, SCR-O14 | Approval | Queue backlog | Already decided | 409, refresh | Product approved |
| OJ-09 | Catalog publication | Publish | Requests publication | Readiness gate; owner approval; status published | SCR-O06, SCR-O14 | Product | Many checks | Not ready | List failing checks | Visible in storefront |
| OJ-10 | Order monitoring | Keep orders moving | Monitors orders | Filters, transitions with reasons | SCR-O18 | Order | Manual forwarding | Payment mismatch | Hold + investigate | Orders shipped |
| OJ-11 | Fulfillment oversight | Catch delays | Watches fulfillments | Exception flags (WF-08) | SCR-O19 | Fulfillment | No tracking from supplier | Late > 48 h | Escalate + notify customer | Delivered |
| OJ-12 | Customer support | Resolve tickets | Edits drafted reply, sends | WF-05 draft; human send | SCR-O18 | SupportTicket | Repetitive questions | Draft wrong | Human edits; flag eval | Ticket resolved |
| OJ-13 | Business analytics | Understand performance | Reads dashboard/analytics | PFO, margin, funnel | SCR-O04, SCR-O20 | derived | No data yet | - | Explanatory empty state | Decision made |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/CUSTOMER_JOURNEY.md](CUSTOMER_JOURNEY.md)
- [06_UX_UI_DESIGN/USER_FLOW_CATALOG.md](../06_UX_UI_DESIGN/USER_FLOW_CATALOG.md)

## Related requirements

FR-001, FR-002, FR-008, FR-012, FR-014, FR-016, FR-017, FR-025, FR-026, FR-038, FR-023

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
