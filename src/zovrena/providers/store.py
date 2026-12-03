"""D1 persistence for provider operations: quota counters, audit records, owner controls."""
from __future__ import annotations

import secrets
import time


def utc_day(ts: float | None = None) -> str:
    return time.strftime("%Y-%m-%d", time.gmtime(ts if ts is not None else time.time()))


def _id() -> str:
    return f"pcl_{int(time.time() * 1000):012x}{secrets.token_hex(6)}"


class D1Quota:
    """Account-wide daily counter per provider. ``incr`` is a single atomic UPSERT ... RETURNING."""

    def __init__(self, db):
        self.db = db

    async def incr(self, provider_id: str) -> int:
        row = await self.db.first(
            "INSERT INTO provider_usage_daily (provider_id, day, requests) VALUES (?, ?, 1) "
            "ON CONFLICT (provider_id, day) DO UPDATE SET requests = requests + 1 RETURNING requests",
            (provider_id, utc_day()))
        return int(row["requests"]) if row else 1 << 30  # fail closed

    async def month_total(self, provider_id: str) -> int:
        row = await self.db.first(
            "SELECT COALESCE(SUM(requests), 0) AS n FROM provider_usage_daily WHERE provider_id = ? AND day LIKE ?",
            (provider_id, utc_day()[:7] + "-%"))
        return int(row["n"]) if row else 0

    async def usage(self) -> dict[str, dict]:
        rows = await self.db.all(
            "SELECT provider_id, SUM(CASE WHEN day = ? THEN requests ELSE 0 END) AS today, SUM(requests) AS month "
            "FROM provider_usage_daily WHERE day LIKE ? GROUP BY provider_id", (utc_day(), utc_day()[:7] + "-%"))
        return {r["provider_id"]: {"today": int(r["today"] or 0), "month": int(r["month"] or 0)} for r in rows}


def audit_sink(db, *, workspace_id: str | None, correlation_id: str | None, run_id: str | None = None,
               purpose: str | None = None):
    async def sink(entry: dict) -> None:
        await db.batch([(
            "INSERT INTO provider_calls (id, workspace_id, provider_id, capability, mode, outcome, attempts, latency_ms, "
            "error_code, live_denied, correlation_id, run_id, purpose) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [_id(), workspace_id, str(entry.get("provider_id") or "none")[:64], str(entry.get("capability") or "")[:40],
             entry.get("mode") or "none", entry.get("outcome") or "error", int(entry.get("attempts") or 0),
             entry.get("latency_ms"), (entry.get("error_code") or None), (str(entry.get("live_denied") or "")[:500] or None),
             correlation_id, run_id, (purpose or None)])])
    return sink


async def load_controls(db) -> dict[str, dict]:
    try:
        rows = await db.all("SELECT provider_id, enabled, daily_limit FROM provider_controls")
    except Exception:  # table missing (pre-0004 schema): fail open to code defaults, which are still limited
        return {}
    return {r["provider_id"]: {"enabled": int(r["enabled"]), "daily_limit": r["daily_limit"]} for r in rows}
