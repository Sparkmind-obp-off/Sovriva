"""Shared HTTP primitives (request/response/errors/context)."""
from __future__ import annotations

import json
import secrets
import time
from dataclasses import dataclass, field
from typing import Any, Mapping

from ..security.auth import Principal


@dataclass
class HttpRequest:
    method: str
    path: str
    headers: Mapping[str, str] = field(default_factory=dict)
    body: bytes | None = None
    query: Mapping[str, str] = field(default_factory=dict)


@dataclass
class HttpResponse:
    status: int
    body: Any
    headers: dict[str, str] = field(default_factory=dict)

    def encoded(self) -> str:
        return json.dumps(self.body, separators=(",", ":"), ensure_ascii=False)


class ApiError(Exception):
    def __init__(self, status: int, code: str, message: str, details: dict | None = None):
        super().__init__(code)
        self.status, self.code, self.message, self.details = status, code, message, details or {}


def new_id(prefix: str) -> str:
    return f"{prefix}_{int(time.time() * 1000):012x}{secrets.token_hex(6)}"


def now_iso() -> str:
    t = time.time()
    return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(t)) + f".{int((t % 1) * 1000):03d}Z"


@dataclass
class Context:
    request: HttpRequest
    correlation_id: str
    principal: Principal | None = None


@dataclass
class Membership:
    workspace_id: str
    user_id: str
    role: str


