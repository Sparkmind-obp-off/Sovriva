"""Minimal HTTP transport for provider adapters.

Inside a Python Worker (Pyodide) requests go through the Workers ``fetch`` API (``js.fetch``).
Under CPython (local scripts only) ``urllib`` runs in a thread. Unit tests inject a fake
transport and never perform network I/O.

Transport contract: ``await transport(method, url, headers, json_body) -> (status, text)``.
Secrets travel only inside ``headers``/``url`` built by the adapter; this module never logs.
"""
from __future__ import annotations

import asyncio
import json
from typing import Awaitable, Callable

Transport = Callable[[str, str, dict, object], Awaitable[tuple[int, str]]]
HARD_TIMEOUT_MS = 25_000


async def _js_transport(method: str, url: str, headers: dict, body) -> tuple[int, str]:
    import js  # type: ignore
    from pyodide.ffi import to_js  # type: ignore

    init = {"method": method, "headers": headers}
    if body is not None:
        init["body"] = json.dumps(body)
    options = to_js(init, dict_converter=js.Object.fromEntries)
    try:
        options.signal = js.AbortSignal.timeout(HARD_TIMEOUT_MS)
    except Exception:  # pragma: no cover - older runtimes without AbortSignal.timeout
        pass
    response = await js.fetch(url, options)
    return int(response.status), str(await response.text())


async def _urllib_transport(method: str, url: str, headers: dict, body) -> tuple[int, str]:
    import urllib.error
    import urllib.request

    def run():
        data = json.dumps(body).encode() if body is not None else None
        request = urllib.request.Request(url, method=method, headers=headers, data=data)
        try:
            with urllib.request.urlopen(request, timeout=HARD_TIMEOUT_MS / 1000) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read().decode("utf-8", "replace")

    return await asyncio.to_thread(run)


def default_transport() -> Transport:
    try:
        import js  # type: ignore  # noqa: F401
        import pyodide  # type: ignore  # noqa: F401

        return _js_transport
    except ImportError:
        return _urllib_transport
