"""Static assets for the ZOVRENA storefront and Ops console (embedded: Workers have no runtime fs).

Clerk integration uses the official browser bundles hosted on the instance
Frontend API (``@clerk/ui@1`` + ``@clerk/clerk-js@6``, Clerk Core 3). The
publishable key is fetched from ``/api/v1/auth/config``; no key is hard-coded.
All DOM is built with ``createElement``/``textContent`` (no innerHTML) so data
from the API can never inject markup.
"""

FAVICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="14" fill="#0F5E5A"/>'
    '<path d="M18 18h28v6L27 40h19v6H18v-6l19-16H18z" fill="#fff"/></svg>'
)

APP_CSS = r"""
:root{--p:#0F5E5A;--p50:#E8F3F2;--ink:#1F1D1A;--mut:#5E5A54;--bg:#F4F2EF;--ok:#1E6B3A;--warn:#8A5A00;--err:#A3261F;--line:#E2DED8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg);font-size:15px;line-height:1.5;display:flex;flex-direction:column;min-height:100vh}
a{color:var(--p)}header.top{display:flex;align-items:center;gap:14px;padding:10px 20px;background:#fff;border-bottom:1px solid var(--line);flex-wrap:wrap}
.skip-link{position:absolute;left:-999px}.skip-link:focus{left:8px;top:8px;background:#fff;padding:6px 10px;z-index:9}
.brand{font-weight:800;letter-spacing:.08em;color:var(--p);text-decoration:none}.env{font-size:11px;font-weight:700;padding:2px 8px;border-radius:99px;background:var(--p50);color:var(--p)}
.env:empty{display:none}.store-nav{display:flex;gap:14px}.store-nav a{text-decoration:none;font-weight:600}
.spacer{flex:1}.signout,.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 12px;font:inherit;cursor:pointer;color:var(--ink);text-decoration:none;display:inline-block}
main{width:100%;max-width:1180px;margin:0 auto;padding:24px 20px;flex:1}.site-footer{text-align:center;color:var(--mut);font-size:13px;padding:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px;margin-bottom:16px}
.center{display:flex;justify-content:center;padding:40px 16px}h1{font-size:22px;margin:0 0 8px}h2{font-size:17px;margin:0 0 12px}h3{font-size:15px;margin:12px 0 6px}.muted{color:var(--mut)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:16px}.tabs button,.tabs a{border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer;font:inherit;color:var(--ink);text-decoration:none}
.tabs [aria-current=page],.tabs button[aria-selected=true]{background:var(--p);color:#fff;border-color:var(--p)}
button.primary,.btn.primary{background:var(--p);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:inherit;cursor:pointer}
button.danger{background:#fff;color:var(--err);border:1px solid var(--err);border-radius:8px;padding:6px 12px;font:inherit;cursor:pointer}
button:disabled{opacity:.55;cursor:not-allowed}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible,textarea:focus-visible{outline:2px solid var(--p);outline-offset:2px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:8px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--mut);font-weight:600}
tr.clickable{cursor:pointer}tr.clickable:hover{background:var(--p50)}.table-wrap{overflow-x:auto}
.badge{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--p50);color:var(--p)}
.prewrap{white-space:pre-wrap;word-break:break-word}.notice{padding:12px 14px;border-radius:8px;background:#FFF6E5;color:var(--warn);margin:8px 0 16px}.notice.ok{background:#E9F5EC;color:var(--ok)}
.notice.error,.error{background:#FDECEA;color:var(--err)}.skeleton{height:14px;background:linear-gradient(90deg,#eee,#f6f6f6,#eee);border-radius:4px;margin:8px 0}
label{display:block;font-weight:600;margin:10px 0 4px}input,select,textarea{font:inherit;padding:8px;border:1px solid var(--line);border-radius:8px;width:100%;max-width:420px;background:#fff}
textarea{max-width:100%;min-height:90px}input[type=checkbox]{width:auto}.field small{display:block}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:0 20px}
code{font-size:12px;background:var(--bg);padding:1px 4px;border-radius:4px;word-break:break-all}pre{white-space:pre-wrap;background:var(--bg);padding:10px;border-radius:8px;font-size:12px;max-height:420px;overflow:auto}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:16px}.kpi{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px}
.kpi b{display:block;font-size:22px}.kpi span{color:var(--mut);font-size:13px}
.ops{display:grid;grid-template-columns:210px 1fr;gap:20px}.ops nav{display:flex;flex-direction:column;gap:4px}
.ops nav a{padding:7px 10px;border-radius:8px;text-decoration:none;color:var(--ink)}.ops nav a[aria-current=page]{background:var(--p);color:#fff}
.products{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}
.product-card{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--ink);display:flex;flex-direction:column}
.product-card .info{padding:12px}.thumb{aspect-ratio:1/1;width:100%;object-fit:cover;background:var(--p50);display:flex;align-items:center;justify-content:center;color:var(--p);font-weight:700}
.price{font-weight:700;color:var(--ink)}.strike{text-decoration:line-through;color:var(--mut);font-size:13px;margin-left:6px}
.pdp{display:grid;grid-template-columns:minmax(260px,1fr) 1fr;gap:24px}.filters{display:flex;gap:10px;flex-wrap:wrap;align-items:flex-end}.filters>div{min-width:150px}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.qty{width:80px}.right{text-align:right}.total{font-size:18px;font-weight:700}
.hero{background:linear-gradient(135deg,#0F5E5A,#17807A);color:#fff;border-radius:16px;padding:32px;margin-bottom:20px}.hero h1{font-size:28px}.hero p{opacity:.9;max-width:620px}
.timeline{list-style:none;padding:0;margin:0}.timeline li{padding:6px 0 6px 14px;border-left:2px solid var(--p50)}
@media (max-width:760px){.ops,.pdp{grid-template-columns:1fr}.ops nav{flex-direction:row;flex-wrap:wrap}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

# --------------------------------------------------------------------- shared
COMMON_JS = r"""
  const root = document.getElementById('app');
  const userSlot = document.getElementById('user-button');
  const envSlot = document.getElementById('env-badge');
  const page = document.body.dataset.page;
  let clerk = null;
  let uid = 0;

  const el = (tag, attrs, ...kids) => {
    const n = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => {
      if (k.startsWith('on') && typeof v === 'function') n.addEventListener(k.slice(2), v);
      else if (v !== false && v != null) n.setAttribute(k, v === true ? '' : v);
    });
    kids.flat(Infinity).forEach(k => n.append(k instanceof Node ? k : document.createTextNode(String(k ?? ''))));
    return n;
  };
  const render = (...nodes) => { root.replaceChildren(...nodes); window.scrollTo(0, 0); };
  const skeleton = () => el('div', { class: 'card', 'aria-busy': 'true' }, el('div', { class: 'skeleton' }), el('div', { class: 'skeleton' }), el('div', { class: 'skeleton' }));
  const notice = (msg, kind) => el('div', { class: 'notice ' + (kind || ''), role: kind === 'error' ? 'alert' : 'status' }, msg);
  const describe = x => typeof x === 'string' ? x : (x.message || [x.field, x.code].filter(Boolean).join(': ') || JSON.stringify(x));
  const errorBox = e => el('div', { class: 'notice error', role: 'alert' }, e.message || 'Terjadi kesalahan.',
    e.details?.errors ? el('ul', {}, e.details.errors.map(x => el('li', {}, describe(x)))) : '',
    e.details?.blockers ? el('ul', {}, e.details.blockers.map(x => el('li', {}, describe(x)))) : '',
    e.details?.problems ? el('ul', {}, e.details.problems.map(x => el('li', {}, describe(x)))) : '',
    e.cid ? el('div', { class: 'muted' }, 'Kode referensi: ', el('code', {}, e.cid)) : '');
  const showError = (msg, cid) => render(el('div', { class: 'card notice error', role: 'alert' }, msg, cid ? el('div', { class: 'muted' }, 'Kode referensi: ', el('code', {}, cid)) : ''));
  const rp = m => m == null ? '-' : 'Rp\u00a0' + (Number(m) / 100).toLocaleString('id-ID', { maximumFractionDigits: 2 });
  const pct = bps => bps == null ? '-' : (Number(bps) / 100).toLocaleString('id-ID', { maximumFractionDigits: 2 }) + '%';
  const toMinor = v => (v === '' || v == null) ? null : Math.round(Number(v) * 100);
  const fromMinor = m => m == null ? '' : String(Number(m) / 100);
  const toInt = v => (v === '' || v == null) ? null : parseInt(v, 10);
  const fmtDate = s => s ? new Date(s).toLocaleString('id-ID', { dateStyle: 'medium', timeStyle: 'short' }) : '-';
  const badge = v => el('span', { class: 'badge' }, v ?? '-');
  const card = (...kids) => el('section', { class: 'card' }, kids);
  const STATUS_ID = { pending_payment: 'Menunggu pembayaran', paid: 'Dibayar', processing: 'Diproses', shipped: 'Dikirim',
    delivered: 'Diterima', completed: 'Selesai', cancelled: 'Dibatalkan', refunded: 'Direfund', awaiting: 'Menunggu',
    received: 'Diterima', void: 'Batal', unassigned: 'Belum ditugaskan', assigned: 'Ditugaskan', awaiting_approval: 'Menunggu persetujuan',
    requested: 'Diminta ke supplier', exception: 'Kendala' };
  const statusLabel = s => STATUS_ID[s] || s || '-';

  const input = (name, attrs = {}) => el('input', { id: `f-${name}-${++uid}`, name, ...attrs });
  const textarea = (name, value, attrs = {}) => el('textarea', { id: `f-${name}-${++uid}`, name, ...attrs }, value ?? '');
  const select = (name, options, value, attrs = {}) => el('select', { id: `f-${name}-${++uid}`, name, ...attrs },
    options.map(o => { const [v, l] = Array.isArray(o) ? o : [o, o]; return el('option', { value: v, selected: String(v) === String(value ?? '') }, l); }));
  const field = (label, control, hint) => el('div', { class: 'field' }, el('label', { for: control.id }, label), control, hint ? el('small', { class: 'muted' }, hint) : '');
  const checkbox = (name, label, checked) => { const c = el('input', { type: 'checkbox', id: `f-${name}-${++uid}`, name, checked: !!checked }); return el('label', { for: c.id, class: 'row' }, c, label); };

  function form(title, children, label, onSubmit, opts = {}) {
    const msg = el('div', { role: 'status', 'aria-live': 'polite' });
    const btn = el('button', { class: opts.danger ? 'danger' : 'primary', type: 'submit' }, label);
    const f = el('form', { class: 'form', novalidate: opts.novalidate || false, onsubmit: async ev => {
      ev.preventDefault();
      if (opts.confirm && !window.confirm(opts.confirm)) return;
      btn.disabled = true; msg.replaceChildren(notice('Memproses...'));
      const vals = {};
      new FormData(f).forEach((v, k) => { vals[k] = typeof v === 'string' ? v.trim() : v; });
      f.querySelectorAll('input[type=checkbox]').forEach(c => { vals[c.name] = c.checked; });
      try {
        const r = await onSubmit(vals, msg);
        if (r !== false) msg.replaceChildren(notice(typeof r === 'string' ? r : 'Tersimpan.', 'ok'));
      } catch (e) { if (e.message !== 'signed_out' && e.message !== 'session_expired') msg.replaceChildren(errorBox(e)); }
      finally { btn.disabled = false; }
    } }, title ? el('h2', {}, title) : '', children, el('p', {}, btn), msg);
    return f;
  }

  function table(rows, cols, onRow) {
    if (!rows || !rows.length) return el('p', { class: 'muted' }, 'Belum ada data.');
    return el('div', { class: 'table-wrap' }, el('table', {}, el('thead', {}, el('tr', {}, cols.map(c => el('th', { scope: 'col' }, c[1])))),
      el('tbody', {}, rows.map(r => {
        const tr = el('tr', onRow ? { class: 'clickable', tabindex: '0' } : {}, cols.map(c => el('td', {}, c[2] ? c[2](r[c[0]], r) : (r[c[0]] ?? '-'))));
        if (onRow) { tr.addEventListener('click', () => onRow(r)); tr.addEventListener('keydown', ev => { if (ev.key === 'Enter') onRow(r); }); }
        return tr;
      }))));
  }

  async function loadClerk() {
    const cfgRes = await fetch('/api/v1/auth/config', { headers: { Accept: 'application/json' } });
    if (!cfgRes.ok) throw new Error('auth_not_configured');
    const cfg = (await cfgRes.json()).data;
    envSlot.textContent = (cfg.environment || '').toUpperCase();
    const loadScript = (src, attrs = {}) => new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = src; s.async = true; s.crossOrigin = 'anonymous';
      Object.entries(attrs).forEach(([key, value]) => s.setAttribute(key, value));
      s.onload = resolve; s.onerror = () => reject(new Error('clerk_script_failed'));
      document.head.appendChild(s);
    });
    // Clerk Core 3 requires the separately hosted UI bundle before ClerkJS.
    await loadScript(cfg.frontend_api + '/npm/@clerk/ui@1/dist/ui.browser.js');
    await loadScript(cfg.frontend_api + '/npm/@clerk/clerk-js@6/dist/clerk.browser.js', { 'data-clerk-publishable-key': cfg.publishable_key });
    clerk = window.Clerk;
    if (!window.__internal_ClerkUICtor) throw new Error('clerk_ui_bundle_unavailable');
    await clerk.load({
      ui: { ClerkUI: window.__internal_ClerkUICtor },
      signInUrl: '/sign-in', signUpUrl: '/sign-up',
      signInFallbackRedirectUrl: '/app', signUpFallbackRedirectUrl: '/app', afterSignOutUrl: '/'
    });
    return clerk;
  }

  const signIn = () => clerk ? clerk.redirectToSignIn({ redirectUrl: location.href })
    : location.assign('/sign-in?redirect_url=' + encodeURIComponent(location.href));

  async function api(method, path, body, opts = {}) {
    const headers = { Accept: 'application/json', ...(opts.headers || {}) };
    const token = clerk?.session ? await clerk.session.getToken() : null;
    if (token && opts.auth !== false) headers.Authorization = 'Bearer ' + token;
    if (opts.auth === 'required' && !token) { signIn(); throw new Error('signed_out'); }
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    const res = await fetch(path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
    const data = res.status === 204 ? null : await res.json().catch(() => null);
    if (res.status === 401 && opts.auth !== false) { signIn(); throw new Error('session_expired'); }
    if (!res.ok) { const e = new Error(data?.error?.message || 'Permintaan gagal.'); e.status = res.status; e.code = data?.error?.code; e.cid = data?.error?.correlation_id; e.details = data?.error?.details; throw e; }
    return data;
  }

  function clerkFailure(e) {
    if (e.message === 'auth_not_configured') return 'Autentikasi belum dikonfigurasi di server.';
    if (e.message === 'clerk_script_failed') return 'Gagal memuat layanan masuk (Clerk). Periksa koneksi atau pemblokir skrip.';
    if (e.message === 'clerk_ui_bundle_unavailable') return 'Komponen UI Clerk tidak berhasil dimuat. Muat ulang halaman.';
    return null;
  }
"""

# ------------------------------------------------------------------ storefront
STORE_BODY = r"""
  const CART_KEY = 'zovrena_cart_v1';
  const cartRead = () => { try { const c = JSON.parse(localStorage.getItem(CART_KEY) || '[]'); return Array.isArray(c) ? c : []; } catch (_) { return []; } };
  const cartWrite = items => { localStorage.setItem(CART_KEY, JSON.stringify(items.slice(0, 30))); updateCartCount(); };
  const cartCount = () => cartRead().reduce((n, i) => n + (i.quantity || 0), 0);
  function updateCartCount() { const n = document.getElementById('cart-count'); if (n) n.textContent = String(cartCount()); }
  function cartAdd(line) {
    const items = cartRead(); const found = items.find(i => i.variant_id === line.variant_id);
    if (found) found.quantity = Math.min(99, found.quantity + line.quantity); else items.push(line);
    cartWrite(items);
  }
  let storeInfo = null;
  const go = path => { history.pushState({}, '', path); route(); };
  document.addEventListener('click', ev => {
    const a = ev.target.closest && ev.target.closest('a[data-link]');
    if (a && !ev.metaKey && !ev.ctrlKey && a.origin === location.origin) { ev.preventDefault(); go(a.pathname + a.search); }
  });
  window.addEventListener('popstate', () => route());
  const link = (href, ...kids) => el('a', { href, 'data-link': '' }, kids);

  const thumb = (url, title) => url ? el('img', { class: 'thumb', src: url, alt: title || '', loading: 'lazy', referrerpolicy: 'no-referrer' })
    : el('div', { class: 'thumb', role: 'img', 'aria-label': 'Belum ada foto' }, 'ZOVRENA');
  const priceTag = (p, compare) => el('div', {}, el('span', { class: 'price' }, rp(p)), compare && compare > p ? el('span', { class: 'strike' }, rp(compare)) : '');
  const productCard = p => el('a', { class: 'product-card', href: '/produk/' + p.slug, 'data-link': '' }, thumb(p.image_url, p.title),
    el('div', { class: 'info' }, el('div', {}, p.title), priceTag(p.price_minor, p.compare_at_minor),
      p.in_stock === false ? el('span', { class: 'badge' }, 'Stok habis') : ''));

  function storeUnavailable() {
    return card(el('h1', {}, 'Toko belum dibuka'),
      el('p', {}, storeInfo && storeInfo.reason === 'not_configured' ? 'Toko online ZOVRENA sedang disiapkan.' : 'Toko sedang tidak aktif untuk sementara.'),
      el('p', { class: 'muted' }, 'Belum ada produk yang dijual. Silakan kembali lagi nanti.'),
      el('p', {}, el('a', { class: 'btn', href: '/app' }, 'Masuk ke konsol tim')));
  }

  async function viewHome() {
    render(skeleton());
    if (!storeInfo.enabled) return render(storeUnavailable());
    const [featured, cats] = await Promise.all([api('GET', '/api/v1/store/products?featured=1&sort=featured', undefined, { auth: false }),
      api('GET', '/api/v1/store/categories', undefined, { auth: false })]);
    let items = featured.data;
    if (!items.length) items = (await api('GET', '/api/v1/store/products?sort=newest', undefined, { auth: false })).data;
    render(el('section', { class: 'hero', id: 'hero-section' }, el('h1', {}, storeInfo.store_name || 'ZOVRENA'),
        el('p', {}, 'Produk pilihan yang dikurasi tim ZOVRENA. Harga transparan, pesanan dikonfirmasi langsung oleh tim kami.'),
        el('a', { class: 'btn', href: '/produk', 'data-link': '' }, 'Lihat katalog')),
      cats.data.length ? card(el('h2', {}, 'Kategori'), el('div', { class: 'tabs' }, cats.data.map(c => link('/produk?category=' + encodeURIComponent(c.slug), c.name, ' (', c.product_count, ')')))) : '',
      el('h2', {}, featured.data.length ? 'Produk unggulan' : 'Produk terbaru'),
      items.length ? el('div', { class: 'products', id: 'featured-products' }, items.map(productCard)) : el('p', { class: 'muted' }, 'Belum ada produk yang tersedia.'),
      storeInfo.payment_note ? notice(storeInfo.payment_note) : '');
  }

  async function viewCatalog() {
    if (!storeInfo.enabled) return render(storeUnavailable());
    const params = new URLSearchParams(location.search);
    const cats = (await api('GET', '/api/v1/store/categories', undefined, { auth: false })).data;
    const q = input('q', { type: 'search', value: params.get('q') || '', placeholder: 'Cari produk' });
    const cat = select('category', [['', 'Semua kategori'], ...cats.map(c => [c.slug, c.name])], params.get('category'));
    const minP = input('min', { type: 'number', min: '0', value: params.get('min_price') ? Number(params.get('min_price')) / 100 : '' });
    const maxP = input('max', { type: 'number', min: '0', value: params.get('max_price') ? Number(params.get('max_price')) / 100 : '' });
    const sort = select('sort', [['featured', 'Unggulan'], ['newest', 'Terbaru'], ['price_asc', 'Harga terendah'], ['price_desc', 'Harga tertinggi']], params.get('sort') || 'featured');
    const results = el('div', { 'aria-live': 'polite' }, skeleton());
    const apply = ev => {
      if (ev) ev.preventDefault();
      const p = new URLSearchParams();
      if (q.value.trim()) p.set('q', q.value.trim()); if (cat.value) p.set('category', cat.value);
      if (minP.value) p.set('min_price', String(toMinor(minP.value))); if (maxP.value) p.set('max_price', String(toMinor(maxP.value)));
      if (sort.value !== 'featured') p.set('sort', sort.value);
      history.replaceState({}, '', '/produk' + (p.toString() ? '?' + p : '')); load(p);
    };
    async function load(p) {
      results.replaceChildren(skeleton());
      try {
        const rows = (await api('GET', '/api/v1/store/products?' + p.toString(), undefined, { auth: false })).data;
        results.replaceChildren(el('p', { class: 'muted' }, rows.length, ' produk'),
          rows.length ? el('div', { class: 'products' }, rows.map(productCard)) : el('p', {}, 'Tidak ada produk yang cocok dengan filter.'));
      } catch (e) { results.replaceChildren(errorBox(e)); }
    }
    render(el('h1', {}, 'Katalog'), el('form', { class: 'card filters', role: 'search', onsubmit: apply },
      field('Cari', q), field('Kategori', cat), field('Harga min (Rp)', minP), field('Harga maks (Rp)', maxP), field('Urutkan', sort),
      el('div', {}, el('button', { class: 'primary', type: 'submit' }, 'Terapkan'))), results);
    const p = new URLSearchParams(location.search); load(p);
  }

  async function viewProduct(slug) {
    if (!storeInfo.enabled) return render(storeUnavailable());
    render(skeleton());
    let data;
    try { data = (await api('GET', '/api/v1/store/products/' + encodeURIComponent(slug), undefined, { auth: false })).data; }
    catch (e) { if (e.status === 404) return render(card(el('h1', {}, 'Produk tidak ditemukan'), link('/produk', 'Kembali ke katalog'))); throw e; }
    const p = data.product, variants = data.variants;
    const available = variants.filter(v => v.in_stock);
    const varSel = select('variant', variants.map(v => [v.id, `${v.name} - ${rp(v.price_minor)}${v.in_stock ? (v.low_stock ? ' (stok terbatas)' : '') : ' (habis)'}`]), available[0]?.id);
    const qty = input('qty', { type: 'number', min: '1', max: '99', value: '1', class: 'qty' });
    const priceBox = el('div', { class: 'total' });
    const msg = el('div', { role: 'status', 'aria-live': 'polite' });
    const current = () => variants.find(v => v.id === varSel.value);
    const sync = () => { const v = current(); priceBox.replaceChildren(priceTag(v ? v.price_minor : p.price_minor, p.compare_at_minor)); };
    varSel.addEventListener('change', sync); sync();
    const add = el('button', { class: 'primary', type: 'button', disabled: !available.length, onclick: () => {
      const v = current(); const n = Math.max(1, Math.min(99, parseInt(qty.value, 10) || 1));
      if (!v || !v.in_stock) { msg.replaceChildren(notice('Varian ini sedang habis.', 'error')); return; }
      cartAdd({ variant_id: v.id, quantity: n, title: p.title, variant_name: v.name, slug: p.slug, image_url: p.image_url, price_minor: v.price_minor });
      msg.replaceChildren(notice('Ditambahkan ke keranjang. ', 'ok'), link('/keranjang', 'Lihat keranjang'));
    } }, available.length ? 'Tambah ke keranjang' : 'Stok habis');
    const attrs = Object.entries(p.attributes || {});
    const gallery = [p.image_url, ...(p.gallery || [])].filter(Boolean);
    const ship = data.shipping;
    render(el('nav', { class: 'muted', 'aria-label': 'Breadcrumb' }, link('/produk', 'Katalog'), p.category_name ? [' / ', link('/produk?category=' + encodeURIComponent(p.category_slug), p.category_name)] : '', ' / ', p.title),
      el('article', { class: 'pdp card', id: 'product-detail' },
        el('div', {}, thumb(gallery[0], p.title), gallery.length > 1 ? el('div', { class: 'row' }, gallery.slice(1, 6).map(u => el('img', { src: u, alt: '', width: '72', height: '72', loading: 'lazy', referrerpolicy: 'no-referrer', style: 'object-fit:cover;border-radius:8px' }))) : ''),
        el('div', {}, el('h1', {}, p.title), priceBox, p.short_description ? el('p', {}, p.short_description) : '',
          variants.length > 1 ? field('Varian', varSel) : '', field('Jumlah', qty), el('p', {}, add), msg,
          el('p', { class: 'muted' }, ship.flat_shipping_minor ? `Ongkir flat ${rp(ship.flat_shipping_minor)}` : 'Ongkir dikonfirmasi tim saat verifikasi pesanan.',
            ship.free_shipping_threshold_minor ? ` · Gratis ongkir mulai ${rp(ship.free_shipping_threshold_minor)}` : ''),
          p.shipping_info ? el('p', { class: 'muted' }, p.shipping_info) : '')),
      p.description ? card(el('h2', {}, 'Deskripsi'), el('p', { style: 'white-space:pre-wrap' }, p.description)) : '',
      attrs.length || p.weight_grams ? card(el('h2', {}, 'Spesifikasi'), el('table', {}, el('tbody', {},
        attrs.map(([k, v]) => el('tr', {}, el('th', { scope: 'row' }, k), el('td', {}, v))),
        p.weight_grams ? el('tr', {}, el('th', { scope: 'row' }, 'Berat'), el('td', {}, p.weight_grams, ' gram')) : ''))) : '',
      data.related.length ? [el('h2', {}, 'Produk terkait'), el('div', { class: 'products' }, data.related.map(productCard))] : '');
  }

  async function quote(items) {
    return (await api('POST', '/api/v1/store/cart/quote', { items: items.map(i => ({ variant_id: i.variant_id, quantity: i.quantity })) }, { auth: false })).data;
  }

  async function viewCart() {
    if (!storeInfo.enabled) return render(storeUnavailable());
    const items = cartRead();
    if (!items.length) return render(card(el('h1', {}, 'Keranjang kosong'), el('p', {}, link('/produk', 'Mulai belanja'))));
    render(skeleton());
    const q = await quote(items);
    const problems = Object.fromEntries(q.problems.map(p => [p.variant_id, p]));
    const rows = items.map(i => {
      const line = q.lines.find(l => l.variant_id === i.variant_id); const prob = problems[i.variant_id];
      const qty = input('qty', { type: 'number', min: '1', max: '99', value: String(i.quantity), class: 'qty', 'aria-label': 'Jumlah ' + i.title });
      qty.addEventListener('change', () => { const all = cartRead(); const it = all.find(x => x.variant_id === i.variant_id); if (it) { it.quantity = Math.max(1, Math.min(99, parseInt(qty.value, 10) || 1)); cartWrite(all); viewCart(); } });
      const del = el('button', { class: 'danger', type: 'button', onclick: () => { cartWrite(cartRead().filter(x => x.variant_id !== i.variant_id)); viewCart(); } }, 'Hapus');
      return el('tr', {}, el('td', {}, link('/produk/' + i.slug, i.title), el('div', { class: 'muted' }, i.variant_name),
          prob ? el('div', { class: 'error' }, prob.code === 'insufficient_stock' ? `Stok tersedia: ${prob.available}` : 'Tidak tersedia lagi') : ''),
        el('td', {}, line ? rp(line.unit_price_minor) : '-'), el('td', {}, qty), el('td', { class: 'right' }, line ? rp(line.line_total_minor) : '-'), el('td', {}, del));
    });
    render(el('h1', {}, 'Keranjang'), card(el('div', { class: 'table-wrap' }, el('table', {},
        el('thead', {}, el('tr', {}, ['Produk', 'Harga', 'Jumlah', 'Subtotal', ''].map(h => el('th', { scope: 'col' }, h)))), el('tbody', {}, rows))),
      el('p', { class: 'right' }, 'Subtotal: ', rp(q.subtotal_minor)), el('p', { class: 'right' }, 'Ongkir: ', rp(q.shipping_minor)),
      el('p', { class: 'right total' }, 'Total: ', rp(q.total_minor)),
      q.valid ? el('p', { class: 'right' }, el('a', { class: 'btn primary', href: '/checkout', 'data-link': '' }, 'Lanjut ke checkout'))
        : notice('Perbaiki item yang bermasalah sebelum checkout.', 'error')));
  }

  async function viewCheckout() {
    if (!storeInfo.enabled) return render(storeUnavailable());
    const items = cartRead();
    if (!items.length) return go('/keranjang');
    if (!clerk || !clerk.user) return render(card(el('h1', {}, 'Masuk untuk checkout'),
      el('p', {}, 'Masuk dengan akun Google agar Anda dapat melacak pesanan.'), el('button', { class: 'primary', type: 'button', onclick: signIn }, 'Masuk')));
    render(skeleton());
    const [q, profile] = await Promise.all([quote(items), api('GET', '/api/v1/store/me', undefined, { auth: 'required' })]);
    if (!q.valid) return go('/keranjang');
    const prof = profile.data; const addr = (prof.addresses || [])[0] || {};
    const key = sessionStorage.getItem('zovrena_checkout_key') || (crypto.randomUUID ? crypto.randomUUID().replace(/-/g, '') : String(Date.now()) + Math.random().toString(36).slice(2));
    sessionStorage.setItem('zovrena_checkout_key', key);
    const f = form('Data pengiriman', [el('div', { class: 'grid2' },
        field('Nama penerima (wajib)', input('name', { required: true, maxlength: '120', value: prof.full_name || clerk.user.fullName || '', autocomplete: 'name' })),
        field('No. HP/WhatsApp (wajib)', input('phone', { required: true, type: 'tel', maxlength: '20', value: prof.phone || '', autocomplete: 'tel' })),
        field('Email', input('email', { type: 'email', value: clerk.user.primaryEmailAddress?.emailAddress || '', autocomplete: 'email' })),
        field('Alamat (wajib)', input('line1', { required: true, maxlength: '200', value: addr.line1 || '', autocomplete: 'street-address' })),
        field('Kecamatan (wajib)', input('district', { required: true, value: addr.district || '' })),
        field('Kota/Kabupaten (wajib)', input('city', { required: true, value: addr.city || '', autocomplete: 'address-level2' })),
        field('Provinsi (wajib)', input('province', { required: true, value: addr.province || '', autocomplete: 'address-level1' })),
        field('Kode pos (wajib)', input('postal_code', { required: true, inputmode: 'numeric', pattern: '[0-9]{5}', maxlength: '5', value: addr.postal_code || '', autocomplete: 'postal-code' }))),
      notice(storeInfo.payment_note || 'Pembayaran dikonfirmasi manual.'),
      storeInfo.payment_instructions ? el('div', { class: 'notice', id: 'payment-instructions' }, el('strong', {}, 'Cara pembayaran: '), el('div', { class: 'prewrap' }, storeInfo.payment_instructions)) : ''],
      'Buat pesanan (' + rp(q.total_minor) + ')', async v => {
        const res = await api('POST', '/api/v1/store/checkout', {
          items: items.map(i => ({ variant_id: i.variant_id, quantity: i.quantity })), expected_total_minor: q.total_minor,
          contact: { name: v.name, phone: v.phone, email: v.email }, address: { line1: v.line1, district: v.district, city: v.city, province: v.province, postal_code: v.postal_code }
        }, { auth: 'required', headers: { 'Idempotency-Key': key } });
        sessionStorage.removeItem('zovrena_checkout_key'); cartWrite([]);
        go('/akun/pesanan/' + encodeURIComponent(res.data.id) + '?baru=1'); return false;
      });
    render(el('h1', {}, 'Checkout'), el('div', { class: 'pdp' }, card(f),
      card(el('h2', {}, 'Ringkasan'), q.lines.map(l => el('p', { class: 'row' }, el('span', {}, l.title, ' (', l.variant_name, ') x', l.quantity), el('span', { class: 'spacer' }), rp(l.line_total_minor))),
        el('p', {}, 'Ongkir: ', rp(q.shipping_minor)), el('p', { class: 'total' }, 'Total: ', rp(q.total_minor)))));
  }

  async function viewAccount() {
    if (!clerk || !clerk.user) return render(card(el('h1', {}, 'Akun'), el('p', {}, 'Masuk untuk melihat pesanan Anda.'), el('button', { class: 'primary', type: 'button', onclick: signIn }, 'Masuk dengan Google')));
    if (!storeInfo.enabled) return render(storeUnavailable());
    render(skeleton());
    const [profile, orders] = await Promise.all([api('GET', '/api/v1/store/me', undefined, { auth: 'required' }), api('GET', '/api/v1/store/me/orders', undefined, { auth: 'required' })]);
    const prof = profile.data; const addr = (prof.addresses || [])[0] || {};
    render(el('h1', {}, 'Akun saya'), card(el('h2', {}, 'Pesanan'), table(orders.data, [['order_number', 'No. pesanan'], ['created_at', 'Tanggal', fmtDate],
        ['status', 'Status', v => badge(statusLabel(v))], ['payment_status', 'Pembayaran', v => statusLabel(v)], ['total_minor', 'Total', rp]],
        r => go('/akun/pesanan/' + encodeURIComponent(r.id)))),
      card(form('Profil & alamat', [el('div', { class: 'grid2' }, field('Nama', input('full_name', { value: prof.full_name || '', maxlength: '120' })),
          field('No. HP', input('phone', { value: prof.phone || '', maxlength: '20' })), field('Alamat', input('line1', { value: addr.line1 || '' })),
          field('Kecamatan', input('district', { value: addr.district || '' })), field('Kota', input('city', { value: addr.city || '' })),
          field('Provinsi', input('province', { value: addr.province || '' })), field('Kode pos', input('postal_code', { value: addr.postal_code || '', maxlength: '5' })))],
        'Simpan profil', async v => {
          const a = { line1: v.line1, district: v.district, city: v.city, province: v.province, postal_code: v.postal_code };
          await api('PUT', '/api/v1/store/me', { full_name: v.full_name, phone: v.phone, addresses: Object.values(a).some(Boolean) ? [a] : [] }, { auth: 'required' });
          return 'Profil tersimpan.';
        })));
  }

  async function viewOrder(id) {
    if (!clerk || !clerk.user) return signIn();
    render(skeleton());
    const d = (await api('GET', '/api/v1/store/me/orders/' + encodeURIComponent(id), undefined, { auth: 'required' })).data;
    const o = d.order;
    const cancel = o.status === 'pending_payment' ? form('', [], 'Batalkan pesanan', async () => {
      await api('POST', `/api/v1/store/me/orders/${encodeURIComponent(id)}/cancel`, {}, { auth: 'required' }); viewOrder(id); return false;
    }, { danger: true, confirm: 'Batalkan pesanan ini?' }) : '';
    render(link('/akun', '\u2190 Akun saya'), new URLSearchParams(location.search).get('baru') ? notice('Pesanan berhasil dibuat. Tim ZOVRENA akan menghubungi Anda untuk konfirmasi pembayaran.', 'ok') : '',
      card(el('h1', {}, 'Pesanan ', o.order_number), el('p', {}, 'Status: ', badge(statusLabel(o.status)), ' · Pembayaran: ', statusLabel(o.payment_status), ' (manual)'),
        table(d.items, [['title', 'Produk'], ['variant_name', 'Varian'], ['quantity', 'Jml'], ['unit_price_minor', 'Harga', rp], ['line_total_minor', 'Subtotal', rp]]),
        el('p', { class: 'right' }, 'Ongkir: ', rp(o.shipping_minor)), el('p', { class: 'right total' }, 'Total: ', rp(o.total_minor)),
        o.status === 'pending_payment' ? (storeInfo && storeInfo.payment_instructions
          ? el('div', { class: 'notice', id: 'payment-instructions' }, el('strong', {}, 'Cara pembayaran (total ' + rp(o.total_minor) + ', sertakan nomor pesanan ' + o.order_number + '): '), el('div', { class: 'prewrap' }, storeInfo.payment_instructions))
          : notice('Pembayaran online belum aktif. Tim kami akan menghubungi Anda melalui nomor yang Anda berikan.')) : '',
        d.tracking ? el('p', {}, 'Pengiriman: ', d.tracking.courier || '-', ' · Resi ', el('code', {}, d.tracking.tracking_number)) : '', cancel),
      card(el('h2', {}, 'Riwayat'), el('ul', { class: 'timeline' }, d.timeline.map(t => el('li', {}, statusLabel(t.to_status), ' - ', el('span', { class: 'muted' }, fmtDate(t.created_at)))))),
      card(el('h2', {}, 'Alamat pengiriman'), el('p', {}, Object.values(o.shipping_address || {}).filter(Boolean).join(', '))));
  }

  async function route() {
    const path = location.pathname.replace(/\/+$/, '') || '/';
    try {
      if (path === '/') return await viewHome();
      if (path === '/produk') return await viewCatalog();
      if (path.startsWith('/produk/')) return await viewProduct(decodeURIComponent(path.slice(8)));
      if (path === '/keranjang') return await viewCart();
      if (path === '/checkout') return await viewCheckout();
      if (path === '/akun') return await viewAccount();
      if (path.startsWith('/akun/pesanan/')) return await viewOrder(decodeURIComponent(path.slice(14)));
      render(card(el('h1', {}, 'Halaman tidak ditemukan'), link('/', 'Kembali ke beranda')));
    } catch (e) {
      if (e.message === 'signed_out' || e.message === 'session_expired') return;
      render(errorBox(e));
    }
  }

  async function boot() {
    updateCartCount(); render(skeleton());
    try { storeInfo = (await api('GET', '/api/v1/store/info', undefined, { auth: false })).data; }
    catch (e) { storeInfo = { enabled: false, reason: 'unavailable' }; }
    try {
      await loadClerk();
      if (clerk.user) { clerk.mountUserButton(userSlot, { afterSignOutUrl: '/' }); document.getElementById('account-link').textContent = 'Akun saya'; }
    } catch (e) { clerk = null; console.warn('Clerk tidak tersedia:', clerkFailure(e) || e.message); }
    route();
  }
  boot();
"""

STORE_JS = "'use strict';\n(function () {\n" + COMMON_JS + STORE_BODY + "})();\n"

# ----------------------------------------------------------------- ops console
OPS_BODY = r"""
  let ME = null, M = null;
  const ROLE_PERMS = { read: ['owner', 'admin', 'operator', 'analyst'], operate: ['owner', 'admin', 'operator'], admin: ['owner', 'admin'], owner: ['owner'] };
  const has = level => !!M && ROLE_PERMS[level].includes(M.role);
  const wsPath = p => `/api/v1/workspaces/${encodeURIComponent(M.workspace_id)}${p}`;
  const wsApi = (method, p, body) => api(method, wsPath(p), body, { auth: 'required' });
  const go = path => { history.pushState({}, '', path); route(); };
  const link = (href, ...kids) => el('a', { href, 'data-link': '' }, kids);
  document.addEventListener('click', ev => {
    const a = ev.target.closest && ev.target.closest('a[data-link]');
    if (a && !ev.metaKey && !ev.ctrlKey && a.origin === location.origin) { ev.preventDefault(); go(a.pathname + a.search); }
  });
  window.addEventListener('popstate', () => { if (M) route(); });
  const NAV = [['', 'Dashboard', 'read'], ['products', 'Produk', 'read'], ['categories', 'Kategori', 'read'], ['suppliers', 'Supplier', 'read'],
    ['pricing', 'Kalkulator margin', 'read'], ['research', 'Riset', 'read'], ['agents', 'Agen AI', 'read'], ['approvals', 'Persetujuan', 'read'],
    ['orders', 'Pesanan', 'read'], ['providers', 'Penyedia', 'read'], ['settings', 'Pengaturan', 'read'], ['members', 'Anggota', 'admin'], ['audit', 'Audit log', 'admin']];
  function shell(active, ...content) {
    const nav = el('nav', { 'aria-label': 'Navigasi konsol' }, NAV.filter(n => has(n[2])).map(([k, l]) =>
      el('a', { href: '/app' + (k ? '/' + k : ''), 'data-link': '', 'aria-current': k === active ? 'page' : false }, l)));
    render(el('div', { class: 'ops' }, el('aside', {}, el('p', { class: 'muted' }, M.workspace_name, ' · ', badge(M.role)), nav), el('div', { id: 'ops-content' }, content)));
  }
  const area = () => document.getElementById('ops-content');
  const loading = active => shell(active, skeleton());
  const kv = obj => el('table', {}, el('tbody', {}, Object.entries(obj).map(([k, v]) => el('tr', {}, el('th', { scope: 'row' }, k), el('td', {}, v instanceof Node ? v : (v ?? '-'))))));
  const json = v => el('pre', {}, JSON.stringify(v, null, 2));
  const clean = o => { Object.keys(o).forEach(k => (o[k] === undefined || o[k] === '') && delete o[k]); return o; };
  const onErr = e => area().prepend(errorBox(e));

  async function vDashboard() {
    loading('');
    const d = (await wsApi('GET', '/dashboard')).data; const m = d.metrics;
    shell('', el('h1', {}, 'Dashboard'), d.alerts.map(a => notice(a.message, a.level === 'warning' ? '' : 'ok')),
      el('div', { class: 'kpis' }, [['Produk terbit', m.products_published + ' / ' + m.products_total], ['Supplier approved', m.suppliers_approved],
        ['Pesanan', m.orders_total], ['Menunggu bayar', m.orders_pending_payment], ['Pendapatan diterima', rp(m.revenue_received_minor)],
        ['Rata-rata pesanan', rp(m.average_order_value_minor)], ['Persetujuan tertunda', m.pending_approvals], ['Penawaran kedaluwarsa', m.stale_offers]
      ].map(([l, v]) => el('div', { class: 'kpi' }, el('b', {}, v ?? 0), el('span', {}, l)))),
      m.contribution_realized_note ? el('p', { class: 'muted' }, m.contribution_realized_note) : '',
      card(el('h2', {}, 'Persetujuan menunggu'), table(d.pending_approvals, [['action_type', 'Jenis', badge], ['resource_type', 'Resource'], ['risk', 'Risiko'], ['created_at', 'Diajukan', fmtDate]], r => go('/app/approvals/' + r.id))),
      card(el('h2', {}, 'Run agen terbaru'), table(d.recent_runs, [['workflow_id', 'Workflow'], ['status', 'Status', badge], ['duration_ms', 'ms'], ['started_at', 'Mulai', fmtDate]], r => go('/app/agents/runs/' + r.id))),
      d.recent_events.length ? card(el('h2', {}, 'Aktivitas terbaru'), table(d.recent_events, [['created_at', 'Waktu', fmtDate], ['action', 'Aksi'], ['resource_type', 'Resource'], ['actor_id', 'Aktor', v => el('code', {}, v)]])) : '',
      el('p', { class: 'muted' }, 'Mode: pembayaran ', d.modes.payment, ' · penyedia ', d.modes.providers, ' · fulfillment ', d.modes.fulfillment, '. Semua metrik dari data nyata di database.'));
  }

  async function vProducts() {
    loading('products');
    const params = new URLSearchParams(location.search);
    const [rows, cats] = await Promise.all([wsApi('GET', '/products?' + params), wsApi('GET', '/categories')]);
    const status = select('status', [['', 'Semua status'], 'candidate', 'researching', 'review', 'approved', 'published', 'paused', 'rejected'], params.get('status'));
    const q = input('q', { type: 'search', value: params.get('q') || '' });
    const filter = el('form', { class: 'filters', onsubmit: ev => { ev.preventDefault(); const p = new URLSearchParams(); if (q.value) p.set('q', q.value); if (status.value) p.set('status', status.value); go('/app/products?' + p); } },
      field('Cari judul', q), field('Status', status), el('div', {}, el('button', { class: 'btn', type: 'submit' }, 'Filter')));
    const create = has('operate') ? card(form('Produk baru', [el('div', { class: 'grid2' }, field('Judul (wajib)', input('title', { required: true, maxlength: '240' })),
      field('Kategori', select('category_id', [['', '- tanpa kategori -'], ...cats.data.map(c => [c.id, c.name])])),
      field('Harga jual (Rp)', input('price', { type: 'number', min: '1' })), field('Stok awal', input('stock_quantity', { type: 'number', min: '0', value: '0' })), field('SKU', input('sku', { maxlength: '64' })))],
      'Buat produk (kandidat)', async v => {
        const r = await wsApi('POST', '/products', clean({ title: v.title, category_id: v.category_id || null, price_minor: toMinor(v.price) ?? undefined, stock_quantity: toInt(v.stock_quantity) || 0, sku: v.sku }));
        go('/app/products/' + r.data.id); return false; })) : '';
    shell('products', el('h1', {}, 'Produk'), card(filter, table(rows.data, [['title', 'Judul'], ['status', 'Status', badge], ['category_name', 'Kategori'], ['price_minor', 'Harga', rp], ['stock', 'Stok'],
      ['featured', 'Unggulan', v => v ? 'Ya' : '-'], ['updated_at', 'Diperbarui', fmtDate]], r => go('/app/products/' + r.id))), create);
  }

  async function vProduct(id) {
    loading('products');
    const [res, cats, sups] = await Promise.all([wsApi('GET', '/products/' + id), wsApi('GET', '/categories'), wsApi('GET', '/suppliers')]);
    const d = res.data;
    const p = d.product, r = d.readiness, published = p.status === 'published', reload = () => vProduct(id);
    const statuses = published ? ['published', 'paused'] : ['candidate', 'researching', 'review', ...(has('admin') ? ['approved'] : []), 'paused', 'rejected'];
    const edit = has('operate') ? card(form('Edit produk', [el('div', { class: 'grid2' },
        field('Judul', input('title', { value: p.title })), field('Slug', input('slug', { value: p.slug, pattern: '[a-z0-9-]+' })),
        field('Kategori', select('category_id', [['', '- tanpa kategori -'], ...cats.data.map(c => [c.id, c.name])], p.category_id)), field('Status', select('status', statuses, p.status)),
        field('Harga jual (Rp)', input('price', { type: 'number', min: '1', value: fromMinor(p.price_minor), disabled: published }), published ? 'Produk terbit: ubah harga lewat persetujuan.' : ''),
        field('Harga coret (Rp)', input('compare', { type: 'number', min: '1', value: fromMinor(p.compare_at_minor) })),
        field('URL gambar utama (https)', input('image_url', { type: 'url', value: p.image_url || '' })), field('Berat (gram)', input('weight_grams', { type: 'number', min: '1', value: p.weight_grams ?? '' })),
        field('Flag kepatuhan', input('compliance_flags', { type: 'number', min: '0', max: '50', value: p.compliance_flags ?? 0 }))),
      field('Deskripsi singkat', input('short_description', { value: p.short_description || '', maxlength: '300' })), field('Deskripsi', textarea('description', p.description)),
      field('Galeri (satu URL per baris)', textarea('gallery', (p.gallery || []).join('\n'))),
      field('Atribut (kunci: nilai per baris)', textarea('attributes', Object.entries(p.attributes || {}).map(([k, v]) => k + ': ' + v).join('\n'))),
      field('Info pengiriman', textarea('shipping_info', p.shipping_info)), checkbox('featured', 'Tampilkan sebagai unggulan', p.featured)],
      'Simpan perubahan', async v => {
        const body = clean({ title: v.title, slug: v.slug, short_description: v.short_description, description: v.description, image_url: v.image_url, weight_grams: toInt(v.weight_grams) ?? undefined,
          shipping_info: v.shipping_info, compare_at_minor: toMinor(v.compare) ?? undefined });
        body.category_id = v.category_id || null; body.featured = v.featured; body.compliance_flags = toInt(v.compliance_flags) || 0;
        body.gallery = v.gallery.split('\n').map(s => s.trim()).filter(Boolean);
        body.attributes = Object.fromEntries(v.attributes.split('\n').map(s => s.split(':')).filter(x => x.length > 1 && x[0].trim()).map(([k, ...rest]) => [k.trim(), rest.join(':').trim()]));
        if (!published && v.price) body.price_minor = toMinor(v.price);
        if (v.status !== p.status) body.status = v.status;
        await wsApi('PATCH', '/products/' + id, body); reload(); return false; })) : '';
    const variants = card(el('h2', {}, 'Varian & stok'), table(d.variants, [['sku', 'SKU', v => el('code', {}, v)], ['name', 'Nama'], ['price_minor', 'Harga khusus', rp], ['stock_quantity', 'Stok'], ['status', 'Status', badge]],
        has('operate') ? row => { const s = window.prompt(`Stok baru untuk ${row.sku}:`, row.stock_quantity); if (s === null) return;
          wsApi('PATCH', `/products/${id}/variants/${row.id}`, { stock_quantity: parseInt(s, 10) }).then(reload).catch(onErr); } : null),
      has('operate') ? form('Tambah varian', [el('div', { class: 'grid2' }, field('SKU (wajib)', input('sku', { required: true })), field('Nama', input('name')),
        field('Harga khusus (Rp)', input('price', { type: 'number', min: '1', disabled: published })), field('Stok (wajib)', input('stock', { type: 'number', min: '0', required: true, value: '0' })))],
        'Tambah varian', async v => { await wsApi('POST', `/products/${id}/variants`, clean({ sku: v.sku, name: v.name, price_minor: published ? undefined : toMinor(v.price) ?? undefined, stock_quantity: toInt(v.stock) })); reload(); return false; }) : '');
    const offers = card(el('h2', {}, 'Penawaran supplier'), table(d.offers, [['supplier_name', 'Supplier'], ['supplier_status', 'Status supplier', badge], ['supplier_cost_minor', 'Biaya', rp],
        ['shipping_cost_minor', 'Ongkir', rp], ['stock_quantity', 'Stok'], ['status', 'Status', badge], ['stale', 'Segar?', v => v ? 'Kedaluwarsa' : 'Segar'], ['checked_at', 'Dicek', fmtDate]], o => go('/app/suppliers/' + o.supplier_id)),
      has('operate') && sups.data.length ? form('Tambah penawaran', [el('div', { class: 'grid2' }, field('Supplier', select('supplier_id', sups.data.map(s => [s.id, `${s.name} (${s.status})`]))),
        field('Biaya supplier (Rp, wajib)', input('cost', { type: 'number', min: '0', required: true })), field('Ongkir (Rp)', input('ship', { type: 'number', min: '0' })),
        field('Stok supplier', input('stock', { type: 'number', min: '0' })), field('Lead time (hari)', input('lead', { type: 'number', min: '0' })), field('URL sumber', input('source_url', { type: 'url' })))],
        'Simpan penawaran', async v => { await wsApi('POST', `/suppliers/${v.supplier_id}/offers`, clean({ product_id: id, supplier_cost_minor: toMinor(v.cost), shipping_cost_minor: toMinor(v.ship) ?? undefined,
          stock_quantity: toInt(v.stock) ?? undefined, lead_time_days: toInt(v.lead) ?? undefined, source_url: v.source_url })); reload(); return false; }) : '');
    const actions = has('operate') ? card(el('h2', {}, 'Tindakan'),
      !published ? form('', [el('p', { class: 'muted' }, 'Publikasi selalu melalui persetujuan owner dan harus lolos cek kesiapan.')], 'Ajukan publikasi', async () => {
        const res = await wsApi('POST', `/products/${id}/publication-requests`, {}); return 'Diajukan. ID persetujuan: ' + res.data.approval_id; }) : '',
      published ? form('Ajukan perubahan harga', [field('Harga baru (Rp)', input('price', { type: 'number', min: '1', required: true })), field('Alasan (wajib)', input('reason', { required: true }))],
        'Ajukan', async v => { const res = await wsApi('POST', `/products/${id}/price-changes`, { new_price_minor: toMinor(v.price), reason: v.reason });
          return `Diajukan. Margin ${pct(res.data.margin_old_bps)} → ${pct(res.data.margin_new_bps)} (batas ${pct(res.data.margin_floor_bps)}).`; }) : '',
      !p.archived_at ? form('', [], 'Arsipkan produk', async () => { await wsApi('POST', `/products/${id}/archive`, {}); reload(); return false; }, { danger: true, confirm: 'Arsipkan produk ini?' }) : notice('Diarsipkan ' + fmtDate(p.archived_at)),
      el('p', {}, el('button', { class: 'btn', type: 'button', onclick: () => go('/app/agents/listing_preparation?product_id=' + id) }, 'Agen persiapan listing'))) : '';
    shell('products', link('/app/products', '\u2190 Produk'), el('h1', {}, p.title, ' ', badge(p.status)),
      published ? el('p', {}, 'Halaman toko: ', el('a', { href: '/produk/' + p.slug, target: '_blank', rel: 'noopener' }, '/produk/' + p.slug)) : '',
      card(el('h2', {}, 'Kesiapan publikasi'), kv({ 'Siap diajukan': r.ready_for_approval ? 'Ya' : 'Belum', 'Margin kontribusi': r.margin ? pct(r.margin.contribution_margin_bps) : '-',
        'Batas margin': pct(r.margin_floor_bps), 'Penawaran terpilih': r.offer ? `${rp(r.offer.supplier_cost_minor)} + ongkir ${rp(r.offer.shipping_cost_minor)}` : '-' }),
        el('h3', {}, 'Hambatan'), r.blockers.length ? el('ul', {}, r.blockers.map(b => el('li', {}, describe(b)))) : notice('Tidak ada hambatan.', 'ok')),
      edit, variants, offers, actions,
      card(el('h2', {}, 'Riwayat persetujuan'), table(d.approvals, [['action_type', 'Jenis', badge], ['status', 'Status', badge], ['decision_note', 'Catatan'], ['created_at', 'Diajukan', fmtDate]], a => go('/app/approvals/' + a.id))));
  }

  async function vCategories() {
    loading('categories');
    const rows = (await wsApi('GET', '/categories')).data;
    shell('categories', el('h1', {}, 'Kategori'), card(table(rows, [['name', 'Nama'], ['slug', 'Slug', v => el('code', {}, v)], ['status', 'Status', badge], ['product_count', 'Produk']],
        has('operate') ? r => { const name = window.prompt('Nama kategori:', r.name); if (name === null) return;
          const status = window.confirm('Kategori aktif? (OK = aktif, Batal = nonaktif)') ? 'active' : 'inactive';
          wsApi('PATCH', '/categories/' + r.id, { name, status }).then(vCategories).catch(onErr); } : null)),
      has('operate') ? card(form('Kategori baru', [field('Nama (wajib)', input('name', { required: true })), field('Slug (opsional)', input('slug', { pattern: '[a-z0-9-]+' })),
        field('Induk', select('parent_id', [['', '- tidak ada -'], ...rows.map(c => [c.id, c.name])]))],
        'Tambah kategori', async v => { await wsApi('POST', '/categories', clean({ ...v })); vCategories(); return false; })) : '');
  }

  async function vSuppliers() {
    loading('suppliers');
    const rows = (await wsApi('GET', '/suppliers')).data;
    shell('suppliers', el('h1', {}, 'Supplier'), card(table(rows, [['name', 'Nama'], ['status', 'Status', badge], ['fulfillment_model', 'Model'], ['country_code', 'Negara'],
        ['reliability_score', 'Skor'], ['offer_count', 'Penawaran']], r => go('/app/suppliers/' + r.id))),
      has('operate') ? card(form('Supplier baru', [el('div', { class: 'grid2' }, field('Nama (wajib)', input('name', { required: true })),
        field('Model fulfillment', select('fulfillment_model', ['supplier_direct', 'dropship', 'wholesale', 'marketplace'])), field('Negara (ISO-2)', input('country_code', { maxlength: '2', value: 'ID' })),
        field('Nama kontak', input('contact_name')), field('Email kontak', input('contact_email', { type: 'email' })), field('Telepon', input('contact_phone')),
        field('Website', input('website_url', { type: 'url' })), field('Minimal order', input('min_order_qty', { type: 'number', min: '1' }))), field('Catatan', textarea('notes', ''))],
        'Tambah supplier (draft)', async v => { const r = await wsApi('POST', '/suppliers', clean({ ...v, min_order_qty: toInt(v.min_order_qty) ?? undefined })); go('/app/suppliers/' + r.data.id); return false; })) : '');
  }

  async function vSupplier(id) {
    loading('suppliers');
    const d = (await wsApi('GET', '/suppliers/' + id)).data; const s = d.supplier;
    const statuses = ['draft', 'under_review', ...(has('admin') ? ['approved', 'rejected'] : []), 'paused'];
    shell('suppliers', link('/app/suppliers', '\u2190 Supplier'), el('h1', {}, s.name, ' ', badge(s.status)),
      card(kv({ Model: s.fulfillment_model, Negara: s.country_code, Kontak: s.contact_name, Email: s.contact_email, Telepon: s.contact_phone, Website: s.website_url,
        'Minimal order': s.min_order_qty, 'Skor keandalan': s.reliability_score, Catatan: s.notes })),
      s.evaluation && Object.keys(s.evaluation).length ? card(el('h2', {}, 'Evaluasi terakhir'), json(s.evaluation)) : '',
      has('operate') ? card(form('Edit supplier', [el('div', { class: 'grid2' }, field('Status', select('status', statuses.includes(s.status) ? statuses : [s.status, ...statuses], s.status)),
        field('Nama kontak', input('contact_name', { value: s.contact_name || '' })), field('Email', input('contact_email', { type: 'email', value: s.contact_email || '' })),
        field('Telepon', input('contact_phone', { value: s.contact_phone || '' })), field('Minimal order', input('min_order_qty', { type: 'number', min: '1', value: s.min_order_qty ?? '' }))),
        field('Catatan', textarea('notes', s.notes))], 'Simpan', async v => {
          const body = clean({ contact_name: v.contact_name, contact_email: v.contact_email, contact_phone: v.contact_phone, min_order_qty: toInt(v.min_order_qty) ?? undefined });
          body.notes = v.notes; if (v.status !== s.status) body.status = v.status;
          await wsApi('PATCH', '/suppliers/' + id, body); vSupplier(id); return false; }),
        el('p', {}, el('button', { class: 'btn', type: 'button', onclick: () => go('/app/agents/supplier_evaluation?supplier_id=' + id) }, 'Evaluasi checklist (agen)'))) : '',
      card(el('h2', {}, 'Penawaran'), table(d.offers, [['product_title', 'Produk'], ['supplier_cost_minor', 'Biaya', rp], ['shipping_cost_minor', 'Ongkir', rp], ['stock_quantity', 'Stok'],
        ['lead_time_days', 'Lead (hari)'], ['status', 'Status', badge], ['stale', 'Segar?', v => v ? 'Kedaluwarsa' : 'Segar'], ['checked_at', 'Dicek', fmtDate]],
        has('operate') ? o => { const st = window.prompt('Status penawaran (draft/review/approved/paused/rejected). Biarkan sama untuk hanya menandai dicek ulang:', o.status); if (st === null) return;
          wsApi('PATCH', `/suppliers/${id}/offers/${o.id}`, st && st !== o.status ? { status: st, refresh: true } : { refresh: true }).then(() => vSupplier(id)).catch(onErr); } : null)));
  }

  function vPricing() {
    const out = el('div', { 'aria-live': 'polite' });
    const bps = x => x === '' ? undefined : Math.round(Number(x) * 100);
    shell('pricing', el('h1', {}, 'Kalkulator margin'), card(form('Unit economics', [el('div', { class: 'grid2' },
        field('Harga jual (Rp, wajib)', input('price', { type: 'number', min: '1', required: true })), field('Biaya supplier (Rp, wajib)', input('cost', { type: 'number', min: '0', required: true })),
        field('Ongkir (Rp)', input('ship', { type: 'number', min: '0' })), field('Kemasan (Rp)', input('pack', { type: 'number', min: '0' })),
        field('Biaya lain (Rp)', input('other', { type: 'number', min: '0' })), field('Diskon (Rp)', input('disc', { type: 'number', min: '0' })),
        field('Fee marketplace (%)', input('mkt', { type: 'number', min: '0', step: '0.01', placeholder: 'default pengaturan' })),
        field('Fee pembayaran (%)', input('pay', { type: 'number', min: '0', step: '0.01', placeholder: 'default pengaturan' })),
        field('Cadangan retur (%)', input('ret', { type: 'number', min: '0', step: '0.01', placeholder: 'default pengaturan' })),
        field('Skenario harga (Rp, pisahkan koma)', input('scen', { placeholder: '50000, 60000' })))],
      'Hitung', async v => {
        const res = (await wsApi('POST', '/pricing/calculate', clean({ selling_price_minor: toMinor(v.price), supplier_cost_minor: toMinor(v.cost), shipping_cost_minor: toMinor(v.ship) ?? undefined,
          packaging_cost_minor: toMinor(v.pack) ?? undefined, other_cost_minor: toMinor(v.other) ?? undefined, discount_minor: toMinor(v.disc) ?? undefined,
          marketplace_fee_bps: bps(v.mkt), payment_fee_bps: bps(v.pay), return_reserve_bps: bps(v.ret),
          scenario_prices: v.scen ? v.scen.split(',').map(x => toMinor(x.trim())).filter(Boolean) : undefined }))).data;
        const r = res.result;
        const rows = Object.entries(r).filter(([k]) => k.endsWith('_minor')).map(([k, x]) => [k.replace(/_minor$/, ''), rp(x)]);
        out.replaceChildren(card(el('h2', {}, 'Hasil'), notice(r.meets_floor ? 'Memenuhi batas margin.' : 'Di bawah batas margin minimum.', r.meets_floor ? 'ok' : 'error'),
          kv({ 'Margin kontribusi': pct(r.contribution_margin_bps), 'Batas margin': pct(r.margin_floor_bps), ...Object.fromEntries(rows) }),
          res.scenarios.length ? [el('h3', {}, 'Skenario'), json(res.scenarios)] : '', el('p', { class: 'muted' }, 'Metode: ', res.method)));
        return false;
      })), out);
  }

  async function vResearch(id) {
    loading('research');
    if (id) {
      const r = (await wsApi('GET', '/research/' + id)).data;
      return shell('research', link('/app/research', '\u2190 Riset'), el('h1', {}, r.title, ' ', badge(r.status)),
        card(kv({ Rekomendasi: r.recommendation, 'Skor total': r.score?.total, Produk: r.product_id ? link('/app/products/' + r.product_id, 'Lihat produk') : '-', Run: r.run_id ? link('/app/agents/runs/' + r.run_id, r.run_id) : '-' })),
        card(el('h2', {}, 'Bukti terverifikasi (input operator)'), r.verified_evidence.length ? el('ul', {}, r.verified_evidence.map(e => el('li', {}, e.url ? el('a', { href: e.url, target: '_blank', rel: 'noopener noreferrer' }, e.url) : '', ' ', e.note || ''))) : el('p', { class: 'muted' }, 'Tidak ada bukti URL.')),
        card(el('h2', {}, 'Hipotesis (belum diverifikasi)'), el('ul', {}, r.hypotheses.map(h => el('li', {}, typeof h === 'string' ? h : JSON.stringify(h))))),
        card(el('h2', {}, 'Skor & margin'), json({ score: r.score, margin: r.margin })));
    }
    const rows = (await wsApi('GET', '/research')).data;
    const results = el('div', { id: 'research-search-results' });
    const showItems = d => results.replaceChildren(d.notice ? notice(d.notice) : notice(`Sumber: ${d.provider_id} (${d.mode}) · ${d.result_count} hasil. Hasil penyedia adalah hipotesis, bukan bukti terverifikasi.`, 'ok'),
      el('ul', {}, (d.items || []).map(i => el('li', {}, i.url ? el('a', { href: i.url, target: '_blank', rel: 'noopener noreferrer nofollow' }, i.title || i.url) : (i.title || i.statement || ''),
        i.snippet ? el('div', { class: 'muted' }, i.snippet) : '', i.content ? el('pre', { class: 'prewrap' }, String(i.content).slice(0, 3000)) : ''))));
    const tools = has('operate') ? card(el('div', { class: 'grid2' },
      form('Cari di web (penyedia live)', [field('Kata kunci', input('query', { required: true, minlength: '2', maxlength: '300', placeholder: 'mis. tumbler stainless 1 liter' }))],
        'Cari', async v => { showItems((await wsApi('POST', '/research/search', { query: v.query, max_results: 8 })).data); return 'Selesai.'; }),
      form('Ekstrak halaman (URL https)', [field('URL', input('url', { required: true, type: 'url', placeholder: 'https://...' }))],
        'Ekstrak', async v => { showItems((await wsApi('POST', '/research/extract', { url: v.url })).data); return 'Selesai.'; })), results) : '';
    shell('research', el('h1', {}, 'Riset produk'), has('operate') ? el('p', {}, el('button', { class: 'primary', type: 'button', onclick: () => go('/app/agents/product_research') }, 'Riset baru (agen)')) : '', tools,
      card(table(rows, [['title', 'Judul'], ['status', 'Status', badge], ['recommendation', 'Rekomendasi'], ['score', 'Skor'], ['created_at', 'Dibuat', fmtDate]], r => go('/app/research/' + r.id))));
  }

  const RATINGS = ['demand_signal', 'competition_pressure', 'margin_potential', 'shipping_risk', 'return_risk'];
  const CHECKS = ['identity_verified', 'sample_quality_ok', 'shipping_test_ok', 'return_terms_ok', 'price_stable', 'responsive', 'packaging_ok'];
  const AGENT_FORMS = {
    product_research: () => [el('div', { class: 'grid2' }, field('Judul produk (wajib)', input('title', { required: true })), field('Kata kunci', input('keyword')), field('Kategori', input('category')),
      field('Target harga jual (Rp)', input('target', { type: 'number', min: '1' })), field('Biaya supplier (Rp)', input('cost', { type: 'number', min: '0' })), field('Ongkir (Rp)', input('ship', { type: 'number', min: '0' })),
      field('ID supplier (opsional)', input('supplier_id')), field('Flag kepatuhan', input('compliance_flags', { type: 'number', min: '0', value: '0' })),
      ...RATINGS.map(k => field(`Rating ${k} (0-100)`, input('r_' + k, { type: 'number', min: '0', max: '100' })))),
      field('Bukti (per baris: URL https lalu catatan)', textarea('evidence', ''), 'Hanya URL yang Anda periksa sendiri. Tanpa bukti, semua ditandai hipotesis.')],
    listing_preparation: q => [field('ID produk (wajib)', input('product_id', { required: true, value: q.get('product_id') || '' }))],
    supplier_evaluation: q => [field('ID supplier (wajib)', input('supplier_id', { required: true, value: q.get('supplier_id') || '' })), ...CHECKS.map(k => checkbox('c_' + k, k, false))],
    order_exception_analysis: () => [el('p', { class: 'muted' }, 'Tanpa input. Agen memeriksa pesanan & fulfillment yang ada.')],
    support_reply_draft: q => [field('ID pesanan (wajib)', input('order_id', { required: true, value: q.get('order_id') || '' })), field('Pertanyaan pelanggan (wajib)', textarea('question', '', { required: true }))],
    performance_analysis: () => [el('p', { class: 'muted' }, 'Tanpa input. Agen mengagregasi metrik nyata workspace.')],
  };
  function agentInput(wf, v) {
    if (wf === 'product_research') {
      const ratings = {}; RATINGS.forEach(k => { if (v['r_' + k] !== '') ratings[k] = toInt(v['r_' + k]); });
      const evidence = v.evidence.split('\n').map(s => s.trim()).filter(Boolean).map(s => { const [url, ...note] = s.split(/\s+/); return { url, note: note.join(' ') }; });
      return clean({ title: v.title, keyword: v.keyword, category: v.category, target_price_minor: toMinor(v.target) ?? undefined, supplier_cost_minor: toMinor(v.cost) ?? undefined,
        shipping_cost_minor: toMinor(v.ship) ?? undefined, supplier_id: v.supplier_id, compliance_flags: toInt(v.compliance_flags) || 0, ratings, evidence });
    }
    if (wf === 'supplier_evaluation') { const checklist = {}; CHECKS.forEach(k => { checklist[k] = !!v['c_' + k]; }); return { supplier_id: v.supplier_id, checklist }; }
    if (wf === 'listing_preparation') return { product_id: v.product_id };
    if (wf === 'support_reply_draft') return { order_id: v.order_id, question: v.question };
    return {};
  }
  const runResult = res => card(el('h2', {}, 'Hasil run ', badge(res.status)), res.error ? notice(res.error, 'error') : '',
    kv({ Engine: res.engine, 'Durasi (ms)': res.duration_ms, 'Run ID': link('/app/agents/runs/' + res.run_id, res.run_id),
      Persetujuan: res.approval_id ? link('/app/approvals/' + res.approval_id, res.approval_id) : '-', Riset: res.research_id ? link('/app/research/' + res.research_id, res.research_id) : '-' }),
    el('h3', {}, 'Langkah graf'), el('ol', {}, (res.checkpoints || []).map(c => el('li', {}, c.node, ' - ', c.status))), el('h3', {}, 'Output'), json(res.output));

  async function vAgents(wf) {
    loading('agents');
    const res = await wsApi('GET', '/agents'); const list = res.data;
    if (wf) {
      const w = list.find(x => x.id === wf); if (!w) return shell('agents', notice('Workflow tidak ditemukan.', 'error'));
      const out = el('div', { 'aria-live': 'polite' }); const q = new URLSearchParams(location.search);
      return shell('agents', link('/app/agents', '\u2190 Agen'), el('h1', {}, w.name), el('p', {}, w.purpose),
        card(kv({ Engine: w.engine, 'Model bahasa': w.llm_provider, Node: w.nodes.join(' \u2192 '), Tools: w.tools.join(', '), Kebijakan: w.approval_policy })),
        !res.agents_enabled ? notice('Agen dinonaktifkan di pengaturan.', 'error') : '',
        has('operate') ? card(form('Jalankan', AGENT_FORMS[wf] ? AGENT_FORMS[wf](q) : [], 'Jalankan workflow', async v => {
          const r = await wsApi('POST', `/agents/${wf}/runs`, { input: agentInput(wf, v) }); out.replaceChildren(runResult(r.data)); return 'Selesai.'; })) : notice('Peran Anda hanya dapat melihat agen.'), out);
    }
    const runs = (await wsApi('GET', '/agent-runs')).data;
    shell('agents', el('h1', {}, 'Agen AI (LangGraph)'), notice('Agen hanya menyiapkan rekomendasi & draf. Tidak ada aksi eksternal; tindakan penting butuh persetujuan manusia. Model bahasa: template lokal (Rp0), bukan LLM berbayar.'),
      card(table(list, [['name', 'Workflow'], ['purpose', 'Tujuan'], ['runs', 'Run'], ['last_run', 'Terakhir', fmtDate]], w => go('/app/agents/' + w.id))),
      card(el('h2', {}, 'Riwayat run'), table(runs, [['workflow_id', 'Workflow'], ['status', 'Status', badge], ['duration_ms', 'ms'], ['started_by', 'Oleh', v => el('code', {}, v)], ['started_at', 'Mulai', fmtDate]], r => go('/app/agents/runs/' + r.id))));
  }
  async function vRun(id) {
    loading('agents');
    const d = (await wsApi('GET', '/agent-runs/' + id)).data; const r = d.run;
    shell('agents', link('/app/agents', '\u2190 Agen'), el('h1', {}, 'Run ', r.workflow_id, ' ', badge(r.status)),
      card(kv({ Engine: r.engine, 'Durasi (ms)': r.duration_ms, Oleh: r.started_by, Mulai: fmtDate(r.started_at), Korelasi: r.correlation_id, Error: r.error })),
      card(el('h2', {}, 'Input'), json(r.input)), card(el('h2', {}, 'Output'), json(r.output)),
      card(el('h2', {}, 'Checkpoint'), d.checkpoints.map(c => el('details', {}, el('summary', {}, c.step, '. ', c.node), json(c.state)))));
  }

  async function vApprovals(id) {
    loading('approvals');
    if (id) {
      const a = (await wsApi('GET', '/approvals/' + id)).data;
      const base = { product: '/app/products/', order: '/app/orders/', research: '/app/research/' }[a.resource_type];
      return shell('approvals', link('/app/approvals', '\u2190 Persetujuan'), el('h1', {}, a.action_type, ' ', badge(a.status)),
        card(kv({ Resource: base ? link(base + a.resource_id, a.resource_type + ' ' + a.resource_id) : a.resource_id, Risiko: a.risk, Diajukan: `${a.requested_by} · ${fmtDate(a.created_at)}`,
          Diputuskan: a.decided_by ? `${a.decided_by} · ${fmtDate(a.decided_at)}` : '-', Catatan: a.decision_note })),
        card(el('h2', {}, 'Payload'), json(a.payload)), Object.keys(a.result || {}).length ? card(el('h2', {}, 'Hasil'), json(a.result)) : '',
        a.can_decide ? card(form('Keputusan', [field('Keputusan', select('decision', [['approved', 'Setujui'], ['rejected', 'Tolak']])), field('Catatan (wajib)', textarea('note', '', { required: true }))],
          'Kirim keputusan', async v => { const r = await wsApi('POST', `/approvals/${id}/decision`, v); vApprovals(id); return 'Status: ' + r.data.status; }, { confirm: 'Kirim keputusan ini? Tercatat di audit log.' }))
          : a.status === 'pending' ? notice('Peran Anda tidak dapat memutuskan jenis persetujuan ini.') : '');
    }
    const st = new URLSearchParams(location.search).get('status') ?? 'pending';
    const rows = (await wsApi('GET', '/approvals' + (st ? '?status=' + st : ''))).data;
    shell('approvals', el('h1', {}, 'Pusat persetujuan'), el('div', { class: 'tabs' }, [['pending', 'Menunggu'], ['approved', 'Disetujui'], ['rejected', 'Ditolak'], ['failed', 'Gagal'], ['', 'Semua']].map(([k, l]) =>
      el('a', { href: '/app/approvals?status=' + k, 'data-link': '', 'aria-current': st === k ? 'page' : false }, l))),
      card(table(rows, [['action_type', 'Jenis', badge], ['resource_type', 'Resource'], ['risk', 'Risiko'], ['status', 'Status', badge], ['requested_by', 'Pengaju', v => el('code', {}, v)],
        ['created_at', 'Diajukan', fmtDate], ['can_decide', 'Bisa putuskan', v => v ? 'Ya' : '-']], a => go('/app/approvals/' + a.id))));
  }

  async function vOrders() {
    loading('orders');
    const st = new URLSearchParams(location.search).get('status') || '';
    const rows = (await wsApi('GET', '/orders' + (st ? '?status=' + st : ''))).data;
    shell('orders', el('h1', {}, 'Pesanan'), el('div', { class: 'tabs' }, ['', 'pending_payment', 'paid', 'processing', 'shipped', 'delivered', 'completed', 'cancelled', 'refunded'].map(k =>
      el('a', { href: '/app/orders' + (k ? '?status=' + k : ''), 'data-link': '', 'aria-current': st === k ? 'page' : false }, k ? statusLabel(k) : 'Semua'))),
      card(table(rows, [['order_number', 'No.'], ['status', 'Status', v => badge(statusLabel(v))], ['payment_status', 'Pembayaran', statusLabel], ['fulfillment_status', 'Fulfillment', statusLabel],
        ['total_minor', 'Total', rp], ['created_at', 'Dibuat', fmtDate]], o => go('/app/orders/' + o.id))));
  }
  async function vOrder(id) {
    loading('orders');
    const [res, sups] = await Promise.all([wsApi('GET', '/orders/' + id), wsApi('GET', '/suppliers')]);
    const d = res.data;
    const o = d.order, f = d.fulfillment || {}, reload = () => vOrder(id);
    const NEXT = { pending_payment: ['cancelled'], paid: ['processing'], shipped: ['delivered'], delivered: ['completed'] };
    const parts = [];
    if (o.status === 'pending_payment' && has('admin')) parts.push(form('Konfirmasi pembayaran manual', [notice('Tandai dibayar hanya setelah dana benar-benar diterima.'), field('Catatan bukti (wajib)', input('note', { required: true }))],
      'Tandai dibayar', async v => { await wsApi('POST', `/orders/${id}/payments`, v); reload(); return false; }, { confirm: 'Konfirmasi pembayaran sudah diterima?' }));
    if (has('operate') && ['paid', 'processing'].includes(o.status)) parts.push(form('Fulfillment', [el('div', { class: 'grid2' },
        field('Supplier (approved)', select('supplier_id', [['', '- pilih -'], ...sups.data.filter(s => s.status === 'approved').map(s => [s.id, s.name])], f.supplier_id)),
        field('Kurir', input('courier', { value: f.courier || '' })), field('No. resi', input('tracking_number', { value: f.tracking_number || '' }))), field('Catatan', textarea('notes', f.notes))],
      'Simpan fulfillment', async v => { const body = {}; ['supplier_id', 'courier', 'tracking_number'].forEach(k => { if (v[k] && v[k] !== f[k]) body[k] = v[k]; }); if (v.notes !== (f.notes || '')) body.notes = v.notes;
        await wsApi('PATCH', `/orders/${id}/fulfillment`, body); reload(); return false; }));
    if (has('operate') && ['paid', 'processing'].includes(o.status) && ['assigned', 'exception'].includes(f.status)) parts.push(form('', [el('p', { class: 'muted' }, 'Ajukan persetujuan meneruskan pesanan ke supplier (dikirim manual setelah disetujui).')],
      'Ajukan permintaan fulfillment', async () => { const r = await wsApi('POST', `/orders/${id}/fulfillment-requests`, {}); reload(); return 'Diajukan: ' + r.data.approval_id; }));
    if (has('operate') && o.status === 'processing' && f.tracking_number) parts.push(form('', [], 'Tandai dikirim', async () => { await wsApi('PATCH', `/orders/${id}/fulfillment`, { status: 'shipped' }); reload(); return false; }));
    if (has('operate') && NEXT[o.status]) parts.push(form('Ubah status', [field('Status baru', select('to', NEXT[o.status].map(s => [s, statusLabel(s)]))), field('Catatan', input('note'))],
      'Ubah status', async v => { await wsApi('POST', `/orders/${id}/transitions`, v); reload(); return false; }, { confirm: 'Ubah status pesanan?' }));
    if (has('operate') && ['paid', 'processing', 'shipped', 'delivered'].includes(o.status)) parts.push(form('Ajukan refund', [field('Alasan (wajib)', input('reason', { required: true }))],
      'Ajukan refund', async v => { const r = await wsApi('POST', `/orders/${id}/refund-requests`, v); return 'Diajukan: ' + r.data.approval_id + '. Dana dikembalikan manual setelah disetujui owner.'; }, { danger: true }));
    shell('orders', link('/app/orders', '\u2190 Pesanan'), el('h1', {}, 'Pesanan ', o.order_number, ' ', badge(statusLabel(o.status))),
      card(kv({ Pembayaran: `${statusLabel(o.payment_status)} (${o.payment_mode})`, Subtotal: rp(o.subtotal_minor), Ongkir: rp(o.shipping_minor), Total: rp(o.total_minor), Dibuat: fmtDate(o.created_at),
        Pelanggan: o.customer_clerk_user_id, Kontak: Object.values(o.contact || {}).filter(Boolean).join(' · '), Alamat: Object.values(o.shipping_address || {}).filter(Boolean).join(', ') })),
      card(el('h2', {}, 'Item'), table(d.items, [['title', 'Produk'], ['variant_name', 'Varian'], ['quantity', 'Jml'], ['unit_price_minor', 'Harga', rp], ['line_total_minor', 'Subtotal', rp]])),
      card(el('h2', {}, 'Fulfillment ', badge(statusLabel(f.status))), kv({ Supplier: f.supplier_name, Kurir: f.courier, Resi: f.tracking_number, Catatan: f.notes }), parts),
      card(el('h2', {}, 'Riwayat'), table(d.events, [['created_at', 'Waktu', fmtDate], ['from_status', 'Dari', statusLabel], ['to_status', 'Ke', statusLabel], ['actor_id', 'Aktor', v => el('code', {}, v)], ['note', 'Catatan']])),
      card(el('h2', {}, 'Persetujuan terkait'), table(d.approvals, [['action_type', 'Jenis', badge], ['status', 'Status', badge], ['created_at', 'Diajukan', fmtDate]], a => go('/app/approvals/' + a.id))),
      has('operate') ? el('p', {}, el('button', { class: 'btn', type: 'button', onclick: () => go('/app/agents/support_reply_draft?order_id=' + id) }, 'Draf balasan dukungan (agen)')) : '');
  }

  async function vProviders() {
    loading('providers');
    const res = await wsApi('GET', '/providers'); const rows = res.data;
    const real = rows.filter(r => r.daily_limit !== undefined); const other = rows.filter(r => r.daily_limit === undefined);
    const owner = M.role === 'owner';
    const out = el('div', { id: 'provider-test-result' });
    const actions = r => owner && r.state !== 'NOT_IMPLEMENTED' ? el('span', { class: 'row' },
      el('button', { type: 'button', onclick: async ev => { ev.target.disabled = true; out.replaceChildren(notice('Menguji ' + r.provider_id + '...'));
        try { const t = (await wsApi('POST', '/providers/' + r.provider_id + '/test', {})).data; out.replaceChildren(notice(`${r.provider_id}: ${t.mode} · ${t.result_count} hasil · ${t.latency_ms ?? '-'} ms`, 'ok')); }
        catch (e) { out.replaceChildren(errorBox(e)); } finally { ev.target.disabled = false; } } }, 'Uji'),
      el('button', { type: 'button', onclick: async () => { await wsApi('PATCH', '/providers/' + r.provider_id, { enabled: r.state === 'DISABLED' }); vProviders(); } },
        r.state === 'DISABLED' ? 'Aktifkan' : 'Matikan')) : '';
    shell('providers', el('h1', {}, 'Registri penyedia'),
      notice(`Mode live global: ${res.live_flag ? 'AKTIF' : 'nonaktif'}${res.kill_switch ? ' · KILL SWITCH AKTIF' : ''}. Batas harian di bawah kuota gratis tiap penyedia; penyedia berbayar tidak diaktifkan.`),
      card(el('h2', {}, 'Penyedia eksternal'), table(real, [['name', 'Penyedia'], ['capability', 'Kapabilitas'], ['state', 'Status', badge],
        ['secret_configured', 'Kredensial', v => v ? 'Terpasang' : 'Belum'], ['usage_today', 'Hari ini', (v, r) => `${v}/${r.daily_limit}`],
        ['usage_month', 'Bulan ini', (v, r) => r.monthly_limit ? `${v}/${r.monthly_limit}` : v], ['last_error', 'Error terakhir'],
        ['cost_policy', 'Biaya'], ['provider_id', '', (v, r) => actions(r)]]), out),
      card(el('h2', {}, 'Mode internal'), table(other, [['provider_id', 'Penyedia', v => el('code', {}, v)], ['capability', 'Kapabilitas'], ['mode', 'Mode', badge], ['reason', 'Keterangan'], ['cost_policy', 'Biaya']])),
      card(el('h2', {}, 'Log panggilan penyedia'), el('p', {}, link('/app/providers/calls', 'Lihat 200 panggilan terakhir'))));
  }
  async function vProviderCalls() {
    loading('providers');
    const rows = (await wsApi('GET', '/provider-calls')).data;
    shell('providers', link('/app/providers', '\u2190 Penyedia'), el('h1', {}, 'Log panggilan penyedia'),
      card(table(rows, [['created_at', 'Waktu', fmtDate], ['provider_id', 'Penyedia'], ['mode', 'Mode', badge], ['outcome', 'Hasil', badge],
        ['attempts', 'Percobaan'], ['latency_ms', 'ms'], ['error_code', 'Error'], ['purpose', 'Tujuan']])));
  }
  async function vSettings() {
    loading('settings');
    const s = (await wsApi('GET', '/settings')).data; const ro = !has('admin');
    const pctIn = (name, bpsVal) => input(name, { type: 'number', step: '0.01', min: '0', value: bpsVal / 100, disabled: ro });
    shell('settings', el('h1', {}, 'Pengaturan workspace'), ro ? notice('Hanya owner/admin yang dapat mengubah pengaturan.') : '',
      card(form('Toko & ekonomi unit', [el('div', { class: 'grid2' }, field('Nama toko', input('store_name', { value: s.store_name, disabled: ro })),
          field('Batas margin minimum (%)', pctIn('margin', s.margin_floor_bps)), field('Fee marketplace (%)', pctIn('mkt', s.marketplace_fee_bps)),
          field('Fee pembayaran (%)', pctIn('pay', s.payment_fee_bps)), field('Cadangan retur (%)', pctIn('ret', s.return_reserve_bps)),
          field('Ongkir flat (Rp)', input('ship', { type: 'number', min: '0', value: fromMinor(s.flat_shipping_minor), disabled: ro })),
          field('Gratis ongkir mulai (Rp, kosong = tidak ada)', input('free', { type: 'number', min: '0', value: fromMinor(s.free_shipping_threshold_minor), disabled: ro })),
          field('Kesegaran penawaran (jam)', input('fresh', { type: 'number', min: '1', max: '720', value: s.freshness_hours, disabled: ro }))),
        field('Instruksi pembayaran untuk pelanggan (rekening/e-wallet, maks. 1000 karakter)', textarea('payment_instructions', s.payment_instructions || '', { rows: '4', maxlength: '1000', disabled: ro })),
        checkbox('storefront_enabled', 'Toko online aktif (produk terbit tampil publik)', s.storefront_enabled), checkbox('agents_enabled', 'Agen AI aktif', s.agents_enabled),
        el('p', { class: 'muted' }, 'Mode pembayaran: ', s.payment_mode, ' (gateway belum dikonfigurasi).')],
        'Simpan pengaturan', async v => {
          if (ro) return 'Tidak ada perubahan.';
          const bps = x => Math.round(Number(x) * 100);
          await wsApi('PATCH', '/settings', { store_name: v.store_name, margin_floor_bps: bps(v.margin), marketplace_fee_bps: bps(v.mkt), payment_fee_bps: bps(v.pay), return_reserve_bps: bps(v.ret),
            flat_shipping_minor: toMinor(v.ship) || 0, free_shipping_threshold_minor: toMinor(v.free), freshness_hours: toInt(v.fresh), storefront_enabled: v.storefront_enabled, agents_enabled: v.agents_enabled, payment_instructions: v.payment_instructions || '' });
          return 'Pengaturan tersimpan.';
        })),
      card(el('h2', {}, 'Workspace'), kv({ 'Workspace ID': el('code', {}, M.workspace_id), 'User ID Anda': el('code', {}, ME.user_id) }),
        el('p', { class: 'muted' }, 'Toko publik memakai workspace yang ditetapkan di variabel server STOREFRONT_WORKSPACE_ID.')));
  }
  async function vMembers() {
    loading('members');
    const rows = (await wsApi('GET', '/members')).data;
    const roles = M.role === 'owner' ? ['operator', 'analyst', 'admin', 'owner'] : ['operator', 'analyst'];
    shell('members', el('h1', {}, 'Anggota'), card(table(rows, [['clerk_user_id', 'Clerk user ID', v => el('code', {}, v)], ['role', 'Peran', badge], ['status', 'Status', badge], ['created_at', 'Sejak', fmtDate]])),
      card(form('Tambah anggota', [el('p', { class: 'muted' }, 'Pengguna harus sudah masuk sekali dengan Google agar Clerk user ID-nya tersedia.'),
        field('Clerk user ID (wajib)', input('clerk_user_id', { required: true, placeholder: 'user_...', autocomplete: 'off' })), field('Peran', select('role', roles))],
        'Tambah', async v => { await wsApi('POST', '/members', v); vMembers(); return false; })));
  }
  async function vAudit() {
    loading('audit');
    const rows = (await wsApi('GET', '/audit-events')).data;
    shell('audit', el('h1', {}, 'Audit log'), card(table(rows, [['created_at', 'Waktu', fmtDate], ['actor_id', 'Aktor', v => el('code', {}, v)], ['action', 'Aksi'], ['resource_type', 'Resource'],
      ['resource_id', 'ID', v => el('code', {}, v)], ['correlation_id', 'Korelasi', v => el('code', {}, v)]])));
  }

  async function route() {
    const [view, id, sub] = location.pathname.replace(/\/+$/, '').split('/').slice(2).map(decodeURIComponent);
    try {
      switch (view || '') {
        case '': return await vDashboard();
        case 'products': return id ? await vProduct(id) : await vProducts();
        case 'categories': return await vCategories();
        case 'suppliers': return id ? await vSupplier(id) : await vSuppliers();
        case 'pricing': return vPricing();
        case 'research': return await vResearch(id);
        case 'agents': return id === 'runs' && sub ? await vRun(sub) : await vAgents(id);
        case 'approvals': return await vApprovals(id);
        case 'orders': return id ? await vOrder(id) : await vOrders();
        case 'providers': return id === 'calls' ? await vProviderCalls() : await vProviders();
        case 'settings': return await vSettings();
        case 'members': return has('admin') ? await vMembers() : shell('', notice('Tidak diizinkan.', 'error'));
        case 'audit': return has('admin') ? await vAudit() : shell('', notice('Tidak diizinkan.', 'error'));
        default: return shell('', card(el('h1', {}, 'Halaman tidak ditemukan'), link('/app', 'Dashboard')));
      }
    } catch (e) {
      if (e.message === 'signed_out' || e.message === 'session_expired') return;
      (area() || root).replaceChildren(errorBox(e));
    }
  }

  async function showApp() {
    if (!clerk.user) { clerk.redirectToSignIn({ redirectUrl: location.href }); return; }
    if (!userSlot.hasChildNodes()) {
      clerk.mountUserButton(userSlot, { afterSignOutUrl: '/' });
      userSlot.after(el('button', { type: 'button', class: 'signout', onclick: () => clerk.signOut({ redirectUrl: '/' }) }, 'Keluar'));
    }
    render(skeleton());
    ME = (await api('GET', '/api/v1/me', undefined, { auth: 'required' })).data;
    if (ME.memberships.length) { M = ME.memberships[0]; return route(); }
    if (ME.can_create_workspace) return render(card(form('Buat workspace pertama', [field('Nama (wajib)', input('name', { value: 'ZOVRENA', required: true })),
      field('Slug (wajib)', input('slug', { value: 'zovrena', required: true, pattern: '[a-z0-9-]+' }))],
      'Buat workspace', async v => { await api('POST', '/api/v1/workspaces', v, { auth: 'required' }); showApp(); return false; })));
    render(card(el('h1', {}, 'Belum ada akses'), el('p', {}, 'Akun Anda sudah terverifikasi, tetapi belum menjadi anggota workspace ZOVRENA.'),
      el('p', { class: 'muted' }, 'Kirim Clerk user ID berikut ke pemilik workspace: ', el('code', {}, ME.user_id)), el('p', {}, el('a', { href: '/' }, 'Ke toko'))));
  }

  async function boot() {
    render(skeleton());
    try {
      await loadClerk();
      if (page === 'sign-in') { if (clerk.user) return location.assign('/app'); render(el('div', { class: 'center', id: 'clerk-mount' })); clerk.mountSignIn(document.getElementById('clerk-mount'), { signUpUrl: '/sign-up', fallbackRedirectUrl: '/app' }); return; }
      if (page === 'sign-up') { if (clerk.user) return location.assign('/app'); render(el('div', { class: 'center', id: 'clerk-mount' })); clerk.mountSignUp(document.getElementById('clerk-mount'), { signInUrl: '/sign-in', fallbackRedirectUrl: '/app' }); return; }
      await showApp();
    } catch (e) {
      if (e.message === 'signed_out' || e.message === 'session_expired') return;
      showError(clerkFailure(e) || e.message || 'Terjadi kesalahan.', e.cid);
    }
  }
  window.addEventListener('focus', () => { if (clerk && page === 'app' && !clerk.user) clerk.redirectToSignIn({ redirectUrl: location.href }); });
  boot();
"""

APP_JS = "'use strict';\n(function () {\n" + COMMON_JS + OPS_BODY + "})();\n"
