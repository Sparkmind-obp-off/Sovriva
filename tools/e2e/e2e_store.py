import sys; WS = sys.argv[1]; sys.argv=["x","none", WS]
exec(open("tools/e2e/e2e.py").read().split("mode = sys.argv[1]")[0])
W="/api/v1/workspaces/" + sys.argv[-1]; C="user_e2e_customer"; R=[]
def step(n,f):
    try: o=f(); R.append(("PASS",n)); return o
    except Exception as e: R.append((f"FAIL {e!r}"[:250],n))
info=step("store/info enabled", lambda: ok("GET","/api/v1/store/info")["enabled"] or (_ for _ in ()).throw(AssertionError("disabled")))
prods=step("katalog publik", lambda: ok("GET","/api/v1/store/products"))
slug=prods[0]["slug"]
step("cari q=botol", lambda: len(ok("GET","/api/v1/store/products?q=Botol"))==1 or (_ for _ in ()).throw(AssertionError()))
pdp=step("detail produk", lambda: ok("GET",f"/api/v1/store/products/{slug}"))
vid=pdp["variants"][0]["id"]
step("tidak bocor biaya", lambda: "cost" not in json.dumps(pdp) or (_ for _ in ()).throw(AssertionError("leak")))
q=step("quote keranjang", lambda: ok("POST","/api/v1/store/cart/quote",b={"items":[{"variant_id":vid,"quantity":2}]}))
body={"items":[{"variant_id":vid,"quantity":2}],"expected_total_minor":q["total_minor"],"contact":{"name":"Uji","phone":"081234567890"},"address":{"line1":"Jl. Uji 1","district":"Gambir","city":"Jakarta","province":"DKI","postal_code":"10110"}}
step("checkout tanpa login = 401", lambda: call("POST","/api/v1/store/checkout",None,body,{"Idempotency-Key":"e2e-key-000001"})[0]==401 or (_ for _ in ()).throw(AssertionError()))
o=step("checkout", lambda: ok("POST","/api/v1/store/checkout",C,body,h={"Idempotency-Key":"e2e-key-000001"}))
step("checkout ulang idempoten", lambda: ok("POST","/api/v1/store/checkout",C,body,h={"Idempotency-Key":"e2e-key-000001"})["id"]==o["id"] or (_ for _ in ()).throw(AssertionError()))
step("stok berkurang sekali (5->3)", lambda: ok("GET",f"/api/v1/store/products/{slug}")["variants"][0]["in_stock"] and ok("GET",W+f"/products/{pdp['product']['id']}",OWNER)["variants"][0]["stock_quantity"]==3 or (_ for _ in ()).throw(AssertionError()))
step("pesanan pelanggan", lambda: len(ok("GET","/api/v1/store/me/orders",C))==1 or (_ for _ in ()).throw(AssertionError()))
step("isolasi pelanggan lain", lambda: call("GET",f"/api/v1/store/me/orders/{o['id']}","user_other")[0]==404 or (_ for _ in ()).throw(AssertionError()))
step("owner konfirmasi bayar manual", lambda: ok("POST",W+f"/orders/{o['id']}/payments",OWNER,{"note":"Uji transfer"}))
step("profil PUT", lambda: ok("PUT","/api/v1/store/me",C,{"full_name":"Uji","phone":"0812","addresses":[]}))
step("agen support_reply_draft", lambda: ok("POST",W+"/agents/support_reply_draft/runs",OWNER,{"input":{"order_id":o["id"],"question":"Kapan dikirim?"}})["status"]!="failed" or (_ for _ in ()).throw(AssertionError()))
for s,n in R: print(f"{s:<5} {n}")
