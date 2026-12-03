import json, sys, time
sys.path.insert(0, "/home/user/webapp/tests")
from jwt_helpers import claims, make_token
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8787"
ISS = "http://127.0.0.1:8799"
OWNER = [l.split("=", 1)[1].strip() for l in open("/home/user/webapp/.dev.vars") if l.startswith("OWNER_CLERK_USER_IDS=")][0].split(",")[0]
results = []

def token(user):
    now = int(time.time())
    return make_token(claims(sub=user, sid="s_" + user, iss=ISS, exp=now + 3600, iat=now, nbf=now - 5))

def shim(user):
    if not user:
        return "window.__internal_ClerkUICtor=function(){};window.Clerk={user:null,session:null,load:async()=>{},mountUserButton(){},mountSignIn(el){el.textContent='CLERK_SIGNIN_MOUNTED'},redirectToSignIn(){window.__redirected=true},signOut(){}};"
    return ("window.__internal_ClerkUICtor=function(){};window.Clerk={user:{id:%s,fullName:'Uji Pelanggan',primaryEmailAddress:{emailAddress:'uji@example.com'}},"
            "session:{getToken:async()=>%s},load:async()=>{},mountUserButton(el){el.textContent='[user]'},mountSignIn(){},redirectToSignIn(){window.__redirected=true},signOut(){}};"
            % (json.dumps(user), json.dumps(token(user))))

def check(name, cond, detail=""):
    results.append(("PASS" if cond else "FAIL", name, "" if cond else str(detail)[:200]))

def ctx_for(browser, user, mobile=False):
    kw = {"bypass_csp": True}
    if mobile:
        kw.update(viewport={"width": 390, "height": 844}, is_mobile=True)
    ctx = browser.new_context(**kw)
    ctx.route("**/npm/@clerk/**", lambda r: r.fulfill(status=200, content_type="application/javascript",
                                                        body=shim(user) if "clerk-js" in r.request.url else ""))
    return ctx

def errors_on(page):
    return [t for t in page.locator(".notice.error").all_inner_texts() if t.strip()]

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---------------- storefront as anonymous visitor
    ctx = ctx_for(b, None); pg = ctx.new_page(); js_errors = []
    pg.on("pageerror", lambda e: js_errors.append(str(e)))
    pg.goto(BASE + "/"); pg.wait_for_selector("#hero-section", timeout=20000)
    check("toko: beranda tampil hero + produk", pg.locator(".product-card").count() >= 1, pg.content()[:300])
    pg.screenshot(path="/tmp/shots/01_home.png", full_page=True)
    pg.click("text=Lihat katalog"); pg.wait_for_selector("form.filters")
    pg.fill("input[name=q]", "Botol"); pg.click("form.filters button[type=submit]"); pg.wait_for_timeout(1500)
    check("toko: pencarian 'Botol' menemukan produk", pg.locator(".product-card").count() == 1)
    check("toko: URL pencarian tersinkron", "q=Botol" in pg.url, pg.url)
    pg.fill("input[name=q]", "tidakadaxyz"); pg.click("form.filters button[type=submit]"); pg.wait_for_timeout(1500)
    check("toko: hasil kosong ditangani", pg.locator("text=Tidak ada produk yang cocok").count() == 1)
    pg.fill("input[name=q]", ""); pg.click("form.filters button[type=submit]"); pg.wait_for_timeout(1500)
    pg.locator(".product-card").first.click(); pg.wait_for_selector("#product-detail")
    check("toko: halaman detail produk", pg.locator("#product-detail h1").inner_text().startswith("Botol"))
    pg.fill("input[name=qty]", "2"); pg.click("text=Tambah ke keranjang"); pg.wait_for_timeout(500)
    check("toko: badge keranjang = 2", pg.locator("#cart-count").inner_text() == "2", pg.locator("#cart-count").inner_text())
    pg.screenshot(path="/tmp/shots/02_pdp.png", full_page=True)
    pg.click("#cart-link"); pg.wait_for_selector("text=Lanjut ke checkout", timeout=15000)
    check("toko: keranjang menghitung total via API", "Total" in pg.locator("main").inner_text())
    pg.screenshot(path="/tmp/shots/03_cart.png", full_page=True)
    pg.click("text=Lanjut ke checkout"); pg.wait_for_timeout(1500)
    check("toko: checkout anonim meminta login", pg.locator("text=Masuk untuk checkout").count() == 1)
    pg.goto(BASE + "/akun"); pg.wait_for_timeout(2500)
    check("toko: /akun anonim meminta login", pg.locator("text=Masuk untuk melihat pesanan").count() == 1)
    pg.goto(BASE + "/produk/tidak-ada-produk"); pg.wait_for_timeout(2500)
    check("toko: produk tidak ada -> 404 ramah", pg.locator("text=Produk tidak ditemukan").count() == 1)
    check("toko: tanpa error JS (anonim)", not js_errors, js_errors)
    cart_state = ctx.storage_state()
    ctx.close()

    # ---------------- checkout as signed-in customer (cart carried over)
    ctx = ctx_for(b, "user_ui_customer"); pg = ctx.new_page(); js_errors = []
    pg.on("pageerror", lambda e: js_errors.append(str(e)))
    pg.goto(BASE + "/produk"); pg.wait_for_selector(".product-card", timeout=20000)
    pg.locator(".product-card").first.click(); pg.wait_for_selector("#product-detail")
    pg.click("text=Tambah ke keranjang"); pg.goto(BASE + "/checkout"); pg.wait_for_selector("input[name=line1]", timeout=20000)
    pg.fill("input[name=name]", "Uji Pelanggan"); pg.fill("input[name=phone]", "081234567890")
    pg.fill("input[name=line1]", "Jl. Uji 2"); pg.fill("input[name=district]", "Gambir"); pg.fill("input[name=city]", "Jakarta")
    pg.fill("input[name=province]", "DKI Jakarta"); pg.fill("input[name=postal_code]", "10110")
    pg.screenshot(path="/tmp/shots/04_checkout.png", full_page=True)
    pg.click("button:has-text('Buat pesanan')"); pg.wait_for_url("**/akun/pesanan/**", timeout=20000); pg.wait_for_timeout(1500)
    check("toko: checkout membuat pesanan & redirect", pg.locator("text=Pesanan berhasil dibuat").count() == 1, pg.locator("main").inner_text()[:200])
    check("toko: keranjang dikosongkan setelah checkout", pg.locator("#cart-count").inner_text() == "0")
    pg.screenshot(path="/tmp/shots/05_order.png", full_page=True)
    pg.goto(BASE + "/akun"); pg.wait_for_selector("text=Akun saya", timeout=20000)
    check("toko: riwayat pesanan pelanggan", pg.locator("tbody tr").count() >= 1)
    pg.fill("input[name=full_name]", "Uji Diperbarui"); pg.click("text=Simpan profil"); pg.wait_for_timeout(1500)
    check("toko: simpan profil", pg.locator("text=Profil tersimpan.").count() == 1)
    check("toko: tanpa error JS (pelanggan)", not js_errors, js_errors)
    ctx.close()

    # ---------------- mobile layout
    ctx = ctx_for(b, None, mobile=True); pg = ctx.new_page()
    pg.goto(BASE + "/"); pg.wait_for_selector("#hero-section", timeout=20000)
    overflow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    check("toko: mobile 390px tanpa scroll horizontal", overflow <= 1, overflow)
    pg.screenshot(path="/tmp/shots/06_mobile.png", full_page=True)
    ctx.close()

    # ---------------- ops console as owner: all 13 menus
    ctx = ctx_for(b, OWNER); pg = ctx.new_page(); js_errors = []
    pg.on("pageerror", lambda e: js_errors.append(str(e)))
    pg.goto(BASE + "/app"); pg.wait_for_selector(".ops nav", timeout=25000)
    labels = pg.locator(".ops nav a").all_inner_texts()
    check("konsol: owner melihat 13 menu", len(labels) == 13, labels)
    for i, label in enumerate(labels):
        pg.locator(".ops nav a", has_text=label).first.click()
        pg.wait_for_timeout(1800)
        errs = errors_on(pg)
        h1 = pg.locator("#ops-content h1").first.inner_text() if pg.locator("#ops-content h1").count() else ""
        check(f"konsol: menu '{label}' memuat tanpa error", h1 and not errs, errs or "no h1")
        pg.screenshot(path=f"/tmp/shots/ops_{i:02d}.png", full_page=True)
    # forms / interactions
    pg.goto(BASE + "/app/categories"); pg.wait_for_selector("input[name=name]")
    pg.fill("input[name=name]", "Kategori UI"); pg.click("text=Tambah kategori"); pg.wait_for_timeout(2000)
    check("konsol: form tambah kategori", pg.locator("td", has_text="Kategori UI").count() == 1)
    pg.goto(BASE + "/app/pricing"); pg.wait_for_selector("input[name=price]")
    pg.fill("input[name=price]", "150000"); pg.fill("input[name=cost]", "50000"); pg.click("button:has-text('Hitung')"); pg.wait_for_timeout(2000)
    check("konsol: kalkulator margin menampilkan hasil", pg.locator("text=Margin kontribusi").count() >= 1, errors_on(pg))
    pg.goto(BASE + "/app/agents/performance_analysis"); pg.wait_for_selector("button:has-text('Jalankan workflow')")
    pg.click("button:has-text('Jalankan workflow')"); pg.wait_for_selector("text=Langkah graf", timeout=30000)
    check("konsol: jalankan agen LangGraph dari UI", pg.locator("text=langgraph").count() >= 1)
    pg.goto(BASE + "/app/orders"); pg.wait_for_selector("tbody tr", timeout=15000); pg.locator("tbody tr").first.click()
    pg.wait_for_selector("text=Fulfillment", timeout=15000)
    check("konsol: detail pesanan terbuka", not errors_on(pg), errors_on(pg))
    pg.goto(BASE + "/app/products"); pg.wait_for_selector("tbody tr"); pg.locator("tbody tr").first.click()
    pg.wait_for_selector("text=Kesiapan publikasi", timeout=15000)
    check("konsol: detail produk + kesiapan", not errors_on(pg), errors_on(pg))
    pg.screenshot(path="/tmp/shots/ops_product_detail.png", full_page=True)
    check("konsol: tanpa error JS (owner)", not js_errors, js_errors)
    ctx.close()

    # ---------------- non-member cannot see internal data
    ctx = ctx_for(b, "user_ui_stranger"); pg = ctx.new_page()
    pg.goto(BASE + "/app"); pg.wait_for_timeout(5000)
    check("konsol: bukan anggota -> 'Belum ada akses'", pg.locator("text=Belum ada akses").count() == 1, pg.locator("main").inner_text()[:200])
    ctx.close()
    # ---------------- signed-out visitor is redirected to sign-in
    ctx = ctx_for(b, None); pg = ctx.new_page()
    pg.goto(BASE + "/app"); pg.wait_for_timeout(4000)
    check("konsol: belum login -> diarahkan ke sign-in", pg.evaluate("window.__redirected === true"))
    pg.goto(BASE + "/sign-in"); pg.wait_for_timeout(3000)
    check("sign-in: komponen Clerk dipasang", pg.locator("text=CLERK_SIGNIN_MOUNTED").count() == 1)
    ctx.close()
    b.close()

for s, n, d in results:
    print(f"{s}  {n}" + (f"  <- {d}" if d else ""))
print(f"\n{sum(1 for r in results if r[0]=='PASS')}/{len(results)} PASS")
