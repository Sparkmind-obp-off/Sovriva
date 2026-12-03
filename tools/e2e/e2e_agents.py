"""Real-runtime E2E for agent hardening (pywrangler dev + local D1). Usage: e2e_agents.py <workspace_id>

Covers: idempotent agent runs, native checkpoint lifecycle in D1, resume rejection for finished
runs, and (when a run fails with an unexpected node error) the D1 flush -> hydrate -> resume
roundtrip inside Pyodide.
"""
import subprocess
import sys

sys.argv = ["x", "none", sys.argv[1]]
exec(open("tools/e2e/e2e.py").read().split("mode = sys.argv[1]")[0])
W = "/api/v1/workspaces/" + sys.argv[-1]
OP = "user_e2e_operator"
R = []


def step(name, fn):
    try:
        out = fn()
        R.append(("PASS", name))
        return out
    except Exception as e:  # noqa: BLE001
        R.append((f"FAIL {e!r}"[:300], name))
        return None


def check(cond, msg="assert"):
    if not cond:
        raise AssertionError(msg)
    return True


def d1(sql):
    out = subprocess.run(["npx", "--yes", "wrangler", "d1", "execute", "zovrena-production", "--local", "--json",
                          "--command", sql], capture_output=True, text=True, check=True).stdout
    return json.loads(out)[0]["results"]


call("POST", W + "/members", OWNER, {"clerk_user_id": OP, "role": "operator"})
import time
KEY = f"e2e-agent-{int(time.time())}"
H = {"Idempotency-Key": KEY}
first = step("run + Idempotency-Key -> 201", lambda: ok("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, st=(201,), h=H))
step("replay same key -> 200 replayed, same run_id", lambda: (lambda r: check(r["replayed"] and r["run_id"] == first["run_id"]))(
    ok("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, st=(200,), h=H)))
step("D1: one agent_runs row for the key", lambda: check(
    d1(f"SELECT COUNT(*) AS n FROM agent_runs WHERE idempotency_key = '{KEY}'")[0]["n"] == 1))
step("bad Idempotency-Key -> 422", lambda: check(
    call("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, {"Idempotency-Key": "x"})[0] == 422))
step("finished run: no native checkpoint left in D1", lambda: check(
    d1(f"SELECT COUNT(*) AS n FROM langgraph_checkpoints WHERE thread_id = '{first['run_id']}'")[0]["n"] == 0))
step("finished run: node history persisted", lambda: check(
    d1(f"SELECT COUNT(*) AS n FROM agent_checkpoints WHERE run_id = '{first['run_id']}'")[0]["n"] == 2))
step("resume finished run -> 409 agents.not_resumable", lambda: (lambda s_j: check(
    s_j[0] == 409 and s_j[1]["error"]["code"] == "agents.not_resumable"))(call("POST", W + f"/agent-runs/{first['run_id']}/resume", OP, {})))

step("wrongly typed input is a terminal error (not resumable)", lambda: (lambda r: check(
    r["status"] == "failed" and r["error"] == "evidence_invalid" and not r["resumable"], r))(ok(
    "POST", W + "/agents/product_research/runs", OP,
    {"input": {"title": "E2E", "evidence": [{"url": "https://example.com/a", "note": 123}]}}, st=(201,))))

# Resume roundtrip: checkpoint produced under CPython, hydrated from local D1 and resumed inside Pyodide.
rid = step("seed resumable run (CPython checkpoint -> local D1)", lambda: subprocess.run(
    [sys.executable, "tools/e2e/seed_resumable_run.py", sys.argv[-1]], capture_output=True, text=True, check=True
).stdout.strip().splitlines()[-1])
if rid:
    step("D1: native checkpoint present (json serializer)", lambda: check(
        d1(f"SELECT checkpoint_type AS t FROM langgraph_checkpoints WHERE thread_id = '{rid}'")[0]["t"] == "json"))
    step("analyst cannot resume -> 403", lambda: check(call("POST", W + f"/agent-runs/{rid}/resume", "user_e2e_analyst", {})[0] in (403, 404)))
    res = step("resume in Pyodide -> 200 awaiting_approval", lambda: ok("POST", W + f"/agent-runs/{rid}/resume", OP, {}, st=(200,)))
    step("resume ran only pending nodes (collect_evidence first)", lambda: check(
        res["resume_count"] == 1 and res["checkpoints"][0]["node"] == "collect_evidence"
        and "validate_input" not in [c["node"] for c in res["checkpoints"]], res))
    step("approval created exactly once after completion", lambda: check(
        res["status"] == "awaiting_approval" and "approval_id" in res and
        d1(f"SELECT COUNT(*) AS n FROM research_records WHERE run_id = '{rid}'")[0]["n"] == 1, res))
    step("D1: native checkpoint cleared after completion", lambda: check(
        d1(f"SELECT COUNT(*) AS n FROM langgraph_checkpoints WHERE thread_id = '{rid}'")[0]["n"] == 0))
    step("second resume -> 409", lambda: check(call("POST", W + f"/agent-runs/{rid}/resume", OP, {})[0] == 409))
for s, n in R:
    print(f"{s:<5} {n}")
