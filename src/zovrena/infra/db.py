"""Database port with two adapters: Cloudflare D1 (Workers) and sqlite3 (tests).

All SQL uses positional ``?`` parameters (prepared statements only). ``batch``
executes statements atomically: D1 batches run as a single transaction, and
the sqlite adapter wraps them in a transaction.
"""
from __future__ import annotations

import json
import sqlite3
from typing import Any, Protocol, Sequence

Statement = tuple[str, Sequence[Any]]


class DatabaseError(Exception):
    """Underlying database failure (message never returned to clients)."""


class ConstraintViolation(DatabaseError):
    """UNIQUE / FOREIGN KEY / CHECK constraint failure."""


def _classify(message: str) -> type[DatabaseError]:
    lowered = message.lower()
    if "constraint" in lowered or "unique" in lowered:
        return ConstraintViolation
    return DatabaseError


class Database(Protocol):
    async def all(self, sql: str, params: Sequence[Any] = ()) -> list[dict[str, Any]]: ...
    async def first(self, sql: str, params: Sequence[Any] = ()) -> dict[str, Any] | None: ...
    async def batch(self, statements: Sequence[Statement]) -> None: ...


class SqliteDatabase:
    def __init__(self, connection: sqlite3.Connection):
        self._conn = connection
        self._conn.row_factory = sqlite3.Row

    async def all(self, sql, params=()):
        try:
            return [dict(row) for row in self._conn.execute(sql, tuple(params)).fetchall()]
        except sqlite3.Error as exc:
            raise _classify(str(exc))(str(exc)) from exc

    async def first(self, sql, params=()):
        rows = await self.all(sql, params)
        return rows[0] if rows else None

    async def batch(self, statements):
        try:
            with self._conn:
                for sql, params in statements:
                    self._conn.execute(sql, tuple(params))
        except sqlite3.Error as exc:
            raise _classify(str(exc))(str(exc)) from exc


class D1Database:
    """Adapter for the Cloudflare D1 binding inside a Python Worker (Pyodide).

    Results are converted with JSON.stringify -> json.loads, which yields plain
    Python dicts/lists and maps JS null to None without relying on JsProxy
    conversion details. Python ``None`` parameters are bound as JS ``null``
    (D1 rejects ``undefined``).
    """

    def __init__(self, binding: Any):
        # The vendored ``workers`` SDK wraps env bindings (_BindingWrapper) and converts
        # arguments/results; its proxies are destroyed mid-batch. Use the raw JS binding.
        self._db = getattr(binding, "_binding", binding)

    @staticmethod
    def _null():
        try:
            from pyodide.ffi import jsnull  # type: ignore

            return jsnull
        except ImportError:  # pragma: no cover - older Pyodide
            import js  # type: ignore

            return js.JSON.parse("null")

    def _prepare(self, sql: str, params: Sequence[Any]):
        stmt = self._db.prepare(sql)
        if params:
            null = self._null()
            stmt = stmt.bind(*[null if p is None else p for p in params])
        return stmt

    @staticmethod
    def _plain(value):
        """Convert a D1 cell to a plain Python value (JS null/undefined -> None)."""
        if value is None or type(value).__name__ in ("JsNull", "JsUndefined"):
            return None
        if isinstance(value, (str, int, float, bool)):
            return value
        try:  # remaining JS proxies (e.g. ArrayBuffer) -> Python
            return value.to_py()
        except AttributeError:
            return value

    def _rows(self, results):
        # Two runtime shapes: the vendored ``workers`` SDK wraps bindings and returns a
        # Python list of dict-like rows; the raw binding returns a JS array (JsProxy).
        if results is None:
            return []
        if isinstance(results, list):
            return [{str(k): self._plain(v) for k, v in dict(row).items()} for row in results]
        import js  # type: ignore

        payload = js.JSON.stringify(results)
        return json.loads(str(payload)) if payload else []

    async def all(self, sql, params=()):
        try:
            result = await self._prepare(sql, params).all()
            results = result["results"] if isinstance(result, dict) else result.results
            return self._rows(results)
        except Exception as exc:
            raise _classify(str(exc))(str(exc)) from exc

    async def first(self, sql, params=()):
        rows = await self.all(sql, params)
        return rows[0] if rows else None

    async def batch(self, statements):
        from pyodide.ffi import to_js  # type: ignore

        try:
            prepared = [self._prepare(sql, params) for sql, params in statements]
            await self._db.batch(to_js(prepared))
        except Exception as exc:
            raise _classify(str(exc))(str(exc)) from exc
