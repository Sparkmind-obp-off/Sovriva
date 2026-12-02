# Authorization

| Field | Value |
|---|---|
| Document ID | ZOV-08-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```python
async def authorize(principal, workspace_id, permission):
    m = await members.get(workspace_id, principal.user_id)  # D1
    if m is None or m.status != "active":
        raise NotFound()          # no existence leak across tenants
    if permission not in ROLE_PERMISSIONS[m.role]:
        await audit.denied(...)
        raise Forbidden()
    return m
```
Workspace is resolved from the URL/resource, then verified against membership; never from a client header alone. Permission matrix: 16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md. Resource-level checks (e.g. operator may cancel only own runs) happen in services.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md](../16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md)

## Related requirements

FR-003, FR-004

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
