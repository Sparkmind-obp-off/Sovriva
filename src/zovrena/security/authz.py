"""Workspace role-based authorization (deterministic, server-side only).

Operational roles: owner, admin, operator, analyst (read-only).
Customers are not workspace members: storefront access is scoped by the
verified Clerk user id on their own orders/profile only.
"""
from __future__ import annotations

OPERATIONS_ROLES = ("owner", "admin", "operator", "analyst")

_READ = {"workspace.read", "catalog.read", "suppliers.read", "research.read", "orders.read",
         "agents.read", "approvals.read", "pricing.calculate", "dashboard.read"}
_OPERATE = _READ | {"catalog.write", "suppliers.write", "research.run", "agents.run", "orders.manage",
                    "fulfillment.manage", "approvals.request"}
_ADMIN = _OPERATE | {"members.read", "members.manage", "audit.read", "payments.record",
                     "approvals.decide", "settings.read"}
_OWNER = _ADMIN | {"members.grant_privileged", "approvals.decide_financial", "settings.write"}

ROLE_PERMISSIONS: dict[str, frozenset[str]] = {
    "owner": frozenset(_OWNER),
    "admin": frozenset(_ADMIN),
    "operator": frozenset(_OPERATE),
    "analyst": frozenset(_READ),
    "customer": frozenset(),
}

PRIVILEGED_ROLES = frozenset({"owner", "admin"})

# Approval action types whose decision is owner-only (money or public commitments).
FINANCIAL_ACTIONS = frozenset({"price_change", "refund", "product_publication"})


def has_permission(role: str, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, frozenset())


def can_decide(role: str, action_type: str) -> bool:
    if action_type in FINANCIAL_ACTIONS:
        return has_permission(role, "approvals.decide_financial")
    return has_permission(role, "approvals.decide")


def can_manage_member(actor_role: str, target_current_role: str | None, target_new_role: str | None) -> bool:
    """Owners may manage anyone. Admins may only manage and assign operator/analyst."""
    if not has_permission(actor_role, "members.manage"):
        return False
    if has_permission(actor_role, "members.grant_privileged"):
        return True
    if target_current_role is not None and target_current_role in PRIVILEGED_ROLES:
        return False
    if target_new_role is not None and target_new_role in PRIVILEGED_ROLES:
        return False
    return True
