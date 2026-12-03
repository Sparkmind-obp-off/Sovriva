"""Workspace role-based authorization (deterministic, server-side only).

Operational roles (Phase 1): owner, admin, operator, analyst (read-only).
The ``customer`` role exists in the schema for storefront use and grants no
operations permissions.
"""
from __future__ import annotations

OPERATIONS_ROLES = ("owner", "admin", "operator", "analyst")

ROLE_PERMISSIONS: dict[str, frozenset[str]] = {
    "owner": frozenset({"workspace.read", "catalog.read", "members.read", "members.manage", "audit.read",
                        "members.grant_privileged"}),
    "admin": frozenset({"workspace.read", "catalog.read", "members.read", "members.manage", "audit.read"}),
    "operator": frozenset({"workspace.read", "catalog.read"}),
    "analyst": frozenset({"workspace.read", "catalog.read"}),
    "customer": frozenset(),
}

PRIVILEGED_ROLES = frozenset({"owner", "admin"})


def has_permission(role: str, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, frozenset())


def can_manage_member(actor_role: str, target_current_role: str | None, target_new_role: str | None) -> bool:
    """Whether actor may create/modify a membership.

    Owners may manage anyone. Admins may only manage operator/analyst members
    and may only assign operator/analyst roles.
    """
    if not has_permission(actor_role, "members.manage"):
        return False
    if has_permission(actor_role, "members.grant_privileged"):
        return True
    if target_current_role is not None and target_current_role in PRIVILEGED_ROLES:
        return False
    if target_new_role is not None and target_new_role in PRIVILEGED_ROLES:
        return False
    return True
