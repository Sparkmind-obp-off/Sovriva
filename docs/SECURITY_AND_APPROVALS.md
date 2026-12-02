# Security, Roles, and Human Approval

## Authentication

Clerk is the selected authentication provider. Use Clerk for sign-in, session identity, and supported authentication flows. Do not treat a successful login as authorization to perform every operation.

## Authorization

SOVRIVA must enforce authorization server-side. Initial roles:
- Owner: all administrative controls and production approvals.
- Admin: day-to-day operations within granted scope; cannot bypass owner-only production gates.
- Operator: catalog, supplier, and order operations within assigned permissions.
- Analyst: read-only research and analytics.
- Customer: own profile, cart, and orders only.

Role names are application policy and must be stored/mapped in SOVRIVA, not inferred from client-provided claims alone.

## Approval-required actions

Require explicit human approval for:
- enabling a live provider or paid capability;
- publishing a product/listing;
- changing live price or margin policy;
- committing to a supplier or changing supplier terms;
- placing or confirming supplier purchase orders;
- capturing or refunding payments;
- cancelling or modifying customer-impacting orders;
- production database migrations or destructive changes;
- production deployment and domain/security configuration changes.

## Audit events

For every privileged or state-changing action record:
- event ID and correlation ID;
- authenticated actor and effective role;
- action and target resource;
- before/after summary with sensitive values redacted;
- approval request and approver where applicable;
- timestamp and outcome.

## Secret handling

- Use Cloudflare secrets for runtime credentials.
- Use local untracked environment files only for development.
- Never commit Clerk secret keys, provider keys, webhook secrets, or payment credentials.
- Never expose secret values through admin APIs or logs.
- Rotate credentials if they are accidentally disclosed.
