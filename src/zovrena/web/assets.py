"""Static assets for the ZOVRENA Ops console (embedded: Workers have no runtime fs).

Clerk integration uses the official ``@clerk/clerk-js`` browser bundle loaded
from the instance Frontend API (``<frontend_api>/npm/@clerk/clerk-js@5``), the
documented integration for apps without a JS framework. The publishable key is
fetched from ``/api/v1/auth/config`` so no key is hard-coded in assets.
"""

APP_CSS = r"""
:root{--p:#0F5E5A;--p50:#E8F3F2;--ink:#1F1D1A;--mut:#5E5A54;--bg:#F4F2EF;--ok:#1E6B3A;--warn:#8A5A00;--err:#A3261F;--line:#E2DED8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg);font-size:15px;line-height:1.5}
a{color:var(--p)}header.top{display:flex;align-items:center;gap:12px;padding:10px 20px;background:#fff;border-bottom:1px solid var(--line)}
.brand{font-weight:800;letter-spacing:.08em;color:var(--p);text-decoration:none}.env{font-size:11px;font-weight:700;padding:2px 8px;border-radius:99px;background:var(--p50);color:var(--p)}
.spacer{flex:1}.signout{margin-left:8px;border:1px solid var(--line);background:#fff;border-radius:8px;padding:4px 10px;font:inherit;cursor:pointer}main{max-width:1100px;margin:0 auto;padding:24px 20px}.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px;margin-bottom:16px}
.center{display:flex;justify-content:center;padding:40px 16px}h1{font-size:22px;margin:0 0 8px}h2{font-size:17px;margin:0 0 12px}.muted{color:var(--mut)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:16px}.tabs button{border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer;font:inherit}
.tabs button[aria-selected=true]{background:var(--p);color:#fff;border-color:var(--p)}button.primary{background:var(--p);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:inherit;cursor:pointer}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid var(--p);outline-offset:2px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:8px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--mut);font-weight:600}
.badge{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;background:var(--p50);color:var(--p)}.notice{padding:12px 14px;border-radius:8px;background:#FFF6E5;color:var(--warn);margin-bottom:16px}
.error{background:#FDECEA;color:var(--err)}.skeleton{height:14px;background:linear-gradient(90deg,#eee,#f6f6f6,#eee);border-radius:4px;margin:8px 0}
label{display:block;font-weight:600;margin:10px 0 4px}input,select{font:inherit;padding:8px;border:1px solid var(--line);border-radius:8px;width:100%;max-width:360px}
code{font-size:12px;background:var(--bg);padding:1px 4px;border-radius:4px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

APP_JS = r"""
'use strict';
(function () {
  const root = document.getElementById('app');
  const userSlot = document.getElementById('user-button');
  const envSlot = document.getElementById('env-badge');
  const page = document.body.dataset.page;
  let clerk = null;

  const el = (tag, attrs, ...kids) => {
    const n = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => {
      if (k === 'onclick' || k === 'onsubmit' || k === 'onchange') n.addEventListener(k.slice(2), v);
      else if (v !== false && v != null) n.setAttribute(k, v === true ? '' : v);
    });
    kids.flat().forEach(k => n.append(k instanceof Node ? k : document.createTextNode(String(k ?? ''))));
    return n;
  };
  const render = (...nodes) => { root.replaceChildren(...nodes); };
  const skeleton = () => el('div', { class: 'card', 'aria-busy': 'true' }, el('div', { class: 'skeleton' }), el('div', { class: 'skeleton' }));
  const showError = (msg, cid) => render(el('div', { class: 'card notice error', role: 'alert' }, msg, cid ? el('div', { class: 'muted' }, 'Kode referensi: ', el('code', {}, cid)) : ''));

  async function loadClerk() {
    const cfgRes = await fetch('/api/v1/auth/config', { headers: { Accept: 'application/json' } });
    if (!cfgRes.ok) throw new Error('auth_not_configured');
    const cfg = (await cfgRes.json()).data;
    envSlot.textContent = (cfg.environment || '').toUpperCase();
    const loadScript = (src, attrs = {}) => new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = src;
      s.async = true; s.crossOrigin = 'anonymous';
      Object.entries(attrs).forEach(([key, value]) => s.setAttribute(key, value));
      s.onload = resolve; s.onerror = () => reject(new Error('clerk_script_failed'));
      document.head.appendChild(s);
    });
    // Clerk Core 3 requires the separately hosted UI bundle before ClerkJS.
    await loadScript(cfg.frontend_api + '/npm/@clerk/ui@1/dist/ui.browser.js');
    await loadScript(cfg.frontend_api + '/npm/@clerk/clerk-js@6/dist/clerk.browser.js', {
      'data-clerk-publishable-key': cfg.publishable_key
    });
    clerk = window.Clerk;
    if (!window.__internal_ClerkUICtor) throw new Error('clerk_ui_bundle_unavailable');
    await clerk.load({
      ui: { ClerkUI: window.__internal_ClerkUICtor },
      signInUrl: '/sign-in',
      signUpUrl: '/sign-up',
      signInFallbackRedirectUrl: '/app',
      signUpFallbackRedirectUrl: '/app',
      afterSignOutUrl: '/sign-in'
    });
    return clerk;
  }

  async function api(method, path, body) {
    const token = await clerk.session?.getToken();
    if (!token) { clerk.redirectToSignIn({ redirectUrl: location.href }); throw new Error('signed_out'); }
    const headers = { Accept: 'application/json', Authorization: 'Bearer ' + token };
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    const res = await fetch(path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
    const data = res.status === 204 ? null : await res.json().catch(() => null);
    if (res.status === 401) { clerk.redirectToSignIn({ redirectUrl: location.href }); throw new Error('session_expired'); }
    if (!res.ok) { const e = new Error(data?.error?.message || 'Permintaan gagal.'); e.status = res.status; e.cid = data?.error?.correlation_id; e.details = data?.error?.details; throw e; }
    return data;
  }

  function mountUser() {
    clerk.mountUserButton(userSlot, { afterSignOutUrl: '/sign-in' });
    const out = el('button', { type: 'button', class: 'signout', onclick: () => clerk.signOut({ redirectUrl: '/sign-in' }) }, 'Keluar');
    userSlot.after(out);
  }

  function table(rows, cols) {
    if (!rows.length) return el('p', { class: 'muted' }, 'Belum ada data.');
    return el('table', {}, el('thead', {}, el('tr', {}, cols.map(c => el('th', { scope: 'col' }, c[1])))),
      el('tbody', {}, rows.map(r => el('tr', {}, cols.map(c => el('td', {}, c[2] ? c[2](r[c[0]], r) : (r[c[0]] ?? '-')))))));
  }
  const badge = v => el('span', { class: 'badge' }, v);

  const VIEWS = {
    products: { label: 'Produk', path: '/products', cols: [['title', 'Judul'], ['status', 'Status', badge], ['slug', 'Slug'], ['updated_at', 'Diperbarui']] },
    suppliers: { label: 'Supplier', path: '/suppliers', cols: [['name', 'Nama'], ['status', 'Status', badge], ['fulfillment_model', 'Model'], ['country_code', 'Negara']] },
    categories: { label: 'Kategori', path: '/categories', cols: [['name', 'Nama'], ['slug', 'Slug'], ['status', 'Status', badge]] },
    members: { label: 'Anggota', path: '/members', admin: true, cols: [['clerk_user_id', 'Clerk user ID', v => el('code', {}, v)], ['role', 'Peran', badge], ['status', 'Status', badge], ['created_at', 'Sejak']] },
    audit: { label: 'Audit log', path: '/audit-events', admin: true, cols: [['created_at', 'Waktu'], ['actor_id', 'Aktor', v => el('code', {}, v)], ['action', 'Aksi'], ['resource_type', 'Resource'], ['correlation_id', 'Korelasi', v => el('code', {}, v)]] },
  };

  async function showWorkspace(me, membership) {
    const isAdmin = membership.role === 'owner' || membership.role === 'admin';
    const keys = Object.keys(VIEWS).filter(k => !VIEWS[k].admin || isAdmin);
    const content = el('div', { id: 'ws-content' });
    const tabs = el('div', { class: 'tabs', role: 'tablist' });
    async function open(key) {
      tabs.querySelectorAll('button').forEach(b => b.setAttribute('aria-selected', String(b.dataset.key === key)));
      content.replaceChildren(skeleton());
      try {
        const res = await api('GET', `/api/v1/workspaces/${encodeURIComponent(membership.workspace_id)}${VIEWS[key].path}`);
        const extra = key === 'members' ? memberForm(membership, () => open('members')) : '';
        content.replaceChildren(el('div', { class: 'card' }, el('h2', {}, VIEWS[key].label), table(res.data, VIEWS[key].cols), extra));
      } catch (e) { if (e.status) content.replaceChildren(el('div', { class: 'card notice error', role: 'alert' }, e.message, e.cid ? ` (${e.cid})` : '')); }
    }
    keys.forEach(k => tabs.append(el('button', { role: 'tab', 'data-key': k, 'aria-selected': 'false', onclick: () => open(k) }, VIEWS[k].label)));
    render(el('div', { class: 'card' }, el('h1', {}, membership.workspace_name),
      el('p', { class: 'muted' }, 'Peran Anda: ', badge(membership.role), ' · Mode penyedia: simulasi (mock)')),
      el('div', { class: 'notice' }, 'Fase 1: fondasi autentikasi & otorisasi. Pengelolaan katalog/supplier ditambahkan pada fase berikutnya.'),
      tabs, content);
    open('products');
  }

  function memberForm(membership, done) {
    const roles = membership.role === 'owner' ? ['operator', 'analyst', 'admin', 'owner'] : ['operator', 'analyst'];
    const msg = el('div', { role: 'status', 'aria-live': 'polite' });
    const uid = el('input', { id: 'm-uid', name: 'clerk_user_id', placeholder: 'user_...', required: true, autocomplete: 'off' });
    const role = el('select', { id: 'm-role', name: 'role' }, roles.map(r => el('option', { value: r }, r)));
    return el('form', { onsubmit: async ev => {
      ev.preventDefault(); msg.textContent = 'Menyimpan...';
      try { await api('POST', `/api/v1/workspaces/${encodeURIComponent(membership.workspace_id)}/members`, { clerk_user_id: uid.value.trim(), role: role.value }); done(); }
      catch (e) { msg.textContent = e.message; msg.className = 'notice error'; }
    } }, el('h2', {}, 'Tambah anggota'), el('p', { class: 'muted' }, 'Pengguna harus sudah masuk sekali dengan Google agar Clerk user ID-nya tersedia.'),
      el('label', { for: 'm-uid' }, 'Clerk user ID (wajib)'), uid, el('label', { for: 'm-role' }, 'Peran'), role,
      el('p', {}, el('button', { class: 'primary', type: 'submit' }, 'Tambah')), msg);
  }

  function createWorkspaceForm() {
    const msg = el('div', { role: 'status', 'aria-live': 'polite' });
    const name = el('input', { id: 'w-name', value: 'ZOVRENA', required: true });
    const slug = el('input', { id: 'w-slug', value: 'zovrena', required: true, pattern: '[a-z0-9-]+' });
    return el('form', { class: 'card', onsubmit: async ev => {
      ev.preventDefault(); msg.textContent = 'Membuat workspace...';
      try { await api('POST', '/api/v1/workspaces', { name: name.value.trim(), slug: slug.value.trim() }); boot(); }
      catch (e) { msg.textContent = e.message; msg.className = 'notice error'; }
    } }, el('h1', {}, 'Buat workspace pertama'), el('label', { for: 'w-name' }, 'Nama (wajib)'), name,
      el('label', { for: 'w-slug' }, 'Slug (wajib)'), slug, el('p', {}, el('button', { class: 'primary', type: 'submit' }, 'Buat workspace')), msg);
  }

  async function showApp() {
    if (!clerk.user) { clerk.redirectToSignIn({ redirectUrl: location.href }); return; }
    mountUser();
    render(skeleton());
    const me = (await api('GET', '/api/v1/me')).data;
    if (me.memberships.length) return showWorkspace(me, me.memberships[0]);
    if (me.can_create_workspace) return render(createWorkspaceForm());
    render(el('div', { class: 'card' }, el('h1', {}, 'Belum ada akses'),
      el('p', {}, 'Akun Anda sudah terverifikasi, tetapi belum menjadi anggota workspace ZOVRENA.'),
      el('p', { class: 'muted' }, 'Kirim Clerk user ID berikut ke pemilik workspace: ', el('code', {}, me.user_id))));
  }

  async function boot() {
    render(skeleton());
    try {
      await loadClerk();
      if (page === 'sign-in') { if (clerk.user) return location.assign('/app'); render(el('div', { class: 'center', id: 'clerk-mount' })); clerk.mountSignIn(document.getElementById('clerk-mount'), { signUpUrl: '/sign-up', fallbackRedirectUrl: '/app' }); return; }
      if (page === 'sign-up') { if (clerk.user) return location.assign('/app'); render(el('div', { class: 'center', id: 'clerk-mount' })); clerk.mountSignUp(document.getElementById('clerk-mount'), { signInUrl: '/sign-in', fallbackRedirectUrl: '/app' }); return; }
      if (page === 'home') { location.replace(clerk.user ? '/app' : '/sign-in'); return; }
      await showApp();
    } catch (e) {
      if (e.message === 'signed_out' || e.message === 'session_expired') return;
      if (e.message === 'auth_not_configured') return showError('Autentikasi belum dikonfigurasi di server.');
      if (e.message === 'clerk_script_failed') return showError('Gagal memuat layanan masuk (Clerk). Pastikan domain ini terdaftar di Clerk.');
      if (e.message === 'clerk_ui_bundle_unavailable') return showError('Komponen UI Clerk tidak berhasil dimuat. Muat ulang halaman atau hubungi administrator.');
      showError(e.message || 'Terjadi kesalahan.', e.cid);
    }
  }
  // Re-render when the session changes in another tab (sign-out / expiry).
  window.addEventListener('focus', () => { if (clerk && page === 'app' && !clerk.user) clerk.redirectToSignIn({ redirectUrl: location.href }); });
  boot();
})();
"""
