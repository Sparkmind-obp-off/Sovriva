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
H = {"Idempotency-Key": "e2e-agent-run-0001"}
first = step("run + Idempotency-Key -> 201", lambda: ok("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, st=(201,), h=H))
step("replay same key -> 200 replayed, same run_id", lambda: (lambda r: check(r["replayed"] and r["run_id"] == first["run_id"]))(
    ok("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, st=(200,), h=H)))
step("D1: one agent_runs row for the key", lambda: check(
    d1("SELECT COUNT(*) AS n FROM agent_runs WHERE idempotency_key = 'e2e-agent-run-0001'")[0]["n"] == 1))
step("bad Idempotency-Key -> 422", lambda: check(
    call("POST", W + "/agents/performance_analysis/runs", OP, {"input": {}}, {"Idempotency-Key": "x"})[0] == 422))
step("finished run: no native checkpoint left in D1", lambda: check(
    d1(f"SELECT COUNT(*) AS n FROM langgraph_checkpoints WHERE thread_id = '{first['run_id']}'")[0]["n"] == 0))
step("finished run: node history persisted", lambda: check(
    d1(f"SELECT COUNT(*) AS n FROM agent_checkpoints WHERE run_id = '{first['run_id']}'")[0]["n"] == 2))
step("resume finished run -> 409 agents.not_resumable", lambda: (lambda s_j: check(
    s_j[0] == 409 and s_j[1]["error"]["code"] == "agents.not_resumable"))(call("POST", W + f"/agent-runs/{first['run_id']}/resume", OP, {})))

# Unexpected node failure -> resumable run (only reachable while such an input bug exists).
crash = step("research with malformed evidence note", lambda: ok(
    "POST", W + "/agents/product_research/runs", OP,
    {"input": {"title": "E2E crash", "evidence": [{"url": "https://example.com/a", "note": 123}]}}, st=(201,)))
if crash and crash.get("resumable"):
    rid = crash["run_id"]
    step("D1: native checkpoint persisted (base64 JSON)", lambda: check(
        d1(f"SELECT checkpoint_type AS t FROM langgraph_checkpoints WHERE thread_id = '{rid}'")[0]["t"] == "json"))
    res = step("resume in Pyodide (hydrate from D1)", lambda: ok("POST", W + f"/agent-runs/{rid}/resume", OP, {}, st=(200,)))
    step("resume ran only the pending node", lambda: check(
        res["resume_count"] == 1 and res["checkpoints"][0]["node"] == "collect_evidence", res))
    step("no approval created for a still-failed run", lambda: check("approval_id" not in res))
else:
    R.append(("SKIP", f"resume roundtrip: no unexpected-failure trigger (run status={crash and crash.get('status')}, "
                      f"error={crash and crash.get('error')})"))
for s, n in R:
    print(f"{s:<5} {n}")
