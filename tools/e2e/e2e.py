"""Local E2E against pywrangler dev (real Pyodide runtime + local D1)."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/home/user/webapp/tests")
from jwt_helpers import claims, make_token
BASE = "http://127.0.0.1:8787"
OWNER = [l.split("=", 1)[1].strip() for l in open("/home/user/webapp/.dev.vars") if l.startswith("OWNER_CLERK_USER_IDS=")][0].split(",")[0]
ISS = "http://127.0.0.1:8799"
def tok(u): return make_token(claims(sub=u, sid="s_" + u, iss=ISS))
def call(m, p, u=None, b=None, h=None):
    hd = {"Content-Type": "application/json", **(h or {})}
    if u: hd["Authorization"] = "Bearer " + tok(u)
    r = urllib.request.Request(BASE + p, method=m, headers=hd, data=json.dumps(b).encode() if b is not None else None)
    try:
        with urllib.request.urlopen(r, timeout=60) as resp: return resp.status, json.loads(resp.read() or b"null")
    except urllib.error.HTTPError as e: return e.code, json.loads(e.read() or b"null")
def ok(m, p, u=None, b=None, st=(200, 201), h=None):
    s, j = call(m, p, u, b, h); assert s in st, (m, p, s, j); return j.get("data", j) if isinstance(j, dict) else j
mode = sys.argv[1]
if mode == "setup":
    s, j = call("GET", "/api/v1/me", OWNER)
    ws = j["data"]["memberships"][0]["workspace_id"] if s == 200 and j["data"]["memberships"] else ok("POST", "/api/v1/workspaces", OWNER, {"name": "ZOVRENA Lokal", "slug": "zovrena-lokal"})["id"]
    print(ws); sys.exit()
ws = sys.argv[2]; W = f"/api/v1/workspaces/{ws}"; OP = "user_e2e_operator"; CUST = "user_e2e_customer"
results = []
def step(name, fn):
    try: out = fn(); results.append((name, "PASS")); return out
    except Exception as e: results.append((name, f"FAIL {e!r}"[:300])); return None
step("401 tanpa token", lambda: (call("GET", W + "/dashboard")[0] == 401) or (_ for _ in ()).throw(AssertionError("not 401")))
step("tambah operator", lambda: call("POST", W + "/members", OWNER, {"clerk_user_id": OP, "role": "operator"}))
step("settings PATCH (owner)", lambda: ok("PATCH", W + "/settings", OWNER, {"storefront_enabled": True, "flat_shipping_minor": 1000000}))
cat = step("buat kategori", lambda: ok("POST", W + "/categories", OP, {"name": "Dapur E2E"}))
p = step("buat produk", lambda: ok("POST", W + "/products", OP, {"title": "Botol E2E 750ml", "category_id": cat["id"], "price_minor": 15000000, "stock_quantity": 5}))
step("edit produk", lambda: ok("PATCH", W + f"/products/{p['id']}", OP, {"description": "Botol stainless double wall untuk uji E2E lokal.", "shipping_info": "1-2 hari kerja", "image_url": "https://example.com/b.jpg"}))
sup = step("buat supplier", lambda: ok("POST", W + "/suppliers", OP, {"name": "Supplier E2E"}))
step("approve supplier (owner)", lambda: ok("PATCH", W + f"/suppliers/{sup['id']}", OWNER, {"status": "approved"}))
step("tambah penawaran", lambda: ok("POST", W + f"/suppliers/{sup['id']}/offers", OP, {"product_id": p["id"], "supplier_cost_minor": 5000000, "shipping_cost_minor": 500000}))
rd = step("readiness", lambda: ok("GET", W + f"/products/{p['id']}/readiness", OP))
apv = step("ajukan publikasi", lambda: ok("POST", W + f"/products/{p['id']}/publication-requests", OP, {}))
step("owner setujui publikasi", lambda: ok("POST", W + f"/approvals/{apv['approval_id']}/decision", OWNER, {"decision": "approved", "note": "E2E lokal"}))
step("dashboard", lambda: ok("GET", W + "/dashboard", OWNER)["metrics"]["products_published"] == 1 or (_ for _ in ()).throw(AssertionError("not published")))
step("kalkulator margin", lambda: ok("POST", W + "/pricing/calculate", OP, {"selling_price_minor": 15000000, "supplier_cost_minor": 5000000}))
for wf, inp in [("performance_analysis", {}), ("order_exception_analysis", {}), ("listing_preparation", {"product_id": p["id"] if p else ""}),
                ("supplier_evaluation", {"supplier_id": sup["id"] if sup else "", "checklist": {"identity_verified": True}}),
                ("product_research", {"title": "Lampu E2E", "target_price_minor": 9000000, "supplier_cost_minor": 3000000})]:
    step(f"agen {wf} (LangGraph/Pyodide)", lambda wf=wf, inp=inp: (lambda r: r["engine"] == "langgraph" and r["status"] != "failed" or (_ for _ in ()).throw(AssertionError(r)))(ok("POST", W + f"/agents/{wf}/runs", OP, {"input": inp})))
print("\n".join(f"{s:<5} {n}" if s == "PASS" else f"{s}  <- {n}" for n, s in results))
print("STORE_PRODUCT", p and p.get("id"))
