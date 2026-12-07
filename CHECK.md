# CHECK.md — makefun-micro-cat-name

Slug: `u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0`
Deadline: 8 Des 2026 00:30 WIB. Entry dir: `~/workspace/makefun-micro/cat-name/`

## Baris entry (181 byte, 180 karakter + LF, 1 baris)

> My cat is called Biscuit because the day I brought him home he climbed into the biscuit tin, fell asleep in the crumbs, and woke up looking so proud of himself that the name stuck.

## Yang dites & hasil

1. **Tes lokal** — `MAKEFUN_OUTPUT_DIR=/tmp/catname-test-out python3 main.py`:
   exit 0; `entry.txt` 181 byte, 1 baris, UTF-8, mode 0644.
2. **Tes gaya grader** — salinan entry ke `/tmp/catname-grader/copy` (file 444,
   dir 555), dijalankan sebagai `nobody` dari cwd `/` dengan
   `MAKEFUN_OUTPUT_DIR` berbeda, dua kali: **keduanya exit 0**, output
   **byte-identical** (sha256 `bf7b2e026ab195e99871efd57801aae44c67ea684c9b9f5f66615f80b732bfce`),
   mode 0644. (Catatan: percobaan pertama gagal traversal karena parent dir
   `/tmp/catname-grader` mode 750 — bukan salah entry; setelah chmod 755,
   kedua run lolos.)
3. **Gate check** — 1–280 karakter: 180 karakter, bukan whitespace saja, satu
   baris. Lolos.
4. **freshness.json** — beacon drand quicknet round 34607063, kanonik, tepat
   287 byte, satu trailing LF, urutan key sesuai spesifikasi.
5. **Git** — root commit `1645389` hanya berisi `.makefun/freshness.json`;
   HEAD `387e21a` berisi semua file (main.py, STRATEGY.md, README.md,
   LICENSE, .makefun/owner.json, .makefun/freshness.json). Repo lokal saja,
   tidak di-push.
6. **README** — 3 live badge make.fun (competition + rank + reward) + tautan
   ke halaman bounty. LICENSE baris pertama `SPDX-License-Identifier: MIT`.
   STRATEGY.md ada. owner.json `{"wallet":"9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv"}`.

## Status

Siap untuk bundle/upload/submit oleh koordinator. Tidak di-bundle, tidak
di-upload, tidak di-submit di sini.
