# Empty, Loading and Error States

| Field | Value |
|---|---|
| Document ID | ZOV-06-018 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| State | Pattern | Copy example (ID) |
|---|---|---|
| Initial loading | Skeleton matching final layout (no spinners for full pages) | - |
| Action loading | Button spinner + disabled | Menyimpan... |
| Empty (first use) | Explain + primary CTA | Belum ada produk. Mulai dengan riset produk pertama Anda. |
| Empty (filtered) | Explain + clear filters | Tidak ada hasil untuk filter ini. |
| Stale data | Warning badge + disabled dependent action | Data harga sudah lebih dari 72 jam. Perbarui penawaran supplier. |
| Mock mode | Info banner on ops and checkout | Mode simulasi: penyedia eksternal tidak aktif. |
| Recoverable error | Inline message + retry | Gagal memuat. Coba lagi. |
| Fatal error | Error page + correlation id + support | Terjadi kesalahan. Kode referensi: 7f3a... |
| Permission denied | Explain + who to ask | Anda tidak memiliki akses. Hubungi pemilik workspace. |
| Quota exceeded | Maintenance banner | Layanan sedang dibatasi sementara. Silakan coba lagi nanti. |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
