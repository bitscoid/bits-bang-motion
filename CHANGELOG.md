# Changelog

## 1.19.1 — 2026-12-07

**Perbaikan sinkronisasi dan kebersihan**
- Daftar gaya explainer kini konsisten enam di mana-mana: SKILL.md langkah 0/tabel paket, `plugin.json`,
  dan `marketplace.json` sebelumnya masih "lima"/"five" sejak kartun panggung masuk di 1.17.0.
- "Jebakan yang sudah memakan korban" tinggal satu sumber: entri yang hanya ada di SKILL.md dipindah
  ke `references/techniques.md` §10; SKILL.md, `voiceover.md`, dan `explainer.md` kini hanya menunjuk.
- Aturan encode < 15 MB selaras §7d/§10: crf tertinggi yang lolos 15 MB dengan grain masih terlihat
  (mulai crf 12) — bukan crf 24 yang menghancurkan grain; bukti VO diunifikasi ke prosedur
  `voiceover.md` (corr > 0,99, puncak di voDelay).
- `tts-gemini.py` tak lagi membakar seluruh kunci saat HTTP 400 biasa — rotasi hanya saat
  429/403/kuota habis; `kepala-ekspresi.py` memakai `sys.exit` alih-alih `assert`;
  `export-frames.mjs`, `snap.mjs`, `svg2png.cjs` memakai `headless: true` (puppeteer ≥22).
- Durasi README selaras SKILL.md (kinetic 15–60 s, bumper 3–8 s, opener 25–40 s, explainer 30–90 s);
  docstring/path skrip diperbaiki (`serve.py`, `svg2png.cjs`, `chip-centring.py`, `tts-gemini.py`);
  inventaris paket menambah `chip-centring.py` dan `kepala-ekspresi.py`; `.gitignore` baru.

## 1.19.0 — 2026-09-15

**Ukuran shot — kamera ke elemen**
- "Zoom in-out" dirumuskan sebagai pergantian ukuran shot (wide ↔ medium close-up ↔ close-up) ke
  elemen yang sedang bercerita, bukan napas kamera beberapa persen yang hampir tak terlihat.
- Panduan memilih target dan waktu, dua tempo gerak, rig kamera dengan skala dari ukuran elemen
  dan klem tepi dunia, label di lapisan layar (`references/techniques.md` §3b).

## 1.18.0 — 2026-09-15

**Video sebagai layer footage**
- Semua starter membawa helper `clip(el, {at, in, out, rate, hold})`: klip video mengikuti jam
  timeline — sinkron saat diputar, tepat saat scrub — dan bisa dipotong, diperlambat, ditahan,
  di-mask, serta dianimasikan bersama elemen lain.
- `scripts/snap.mjs` dan `scripts/export-frames.mjs` menunggu frame klip siap, sehingga ekspor MP4
  tetap presisi frame.
- Panduan pemakaian, sumber klip (file sendiri, generate lewat MCP, stok berlisensi), format, dan
  pola layout di `references/techniques.md` §9b.
- Deliverable tetap `index.html` (+ `assets/` bila memakai klip atau audio), tanpa file peluncur.

## 1.17.0 — 2026-09-14

**Opener dan promo**
- Kerangka dipilih, bukan diwarisi: tiga kandidat konsep dari menu 19 konsep, sidik jari
  struktur yang dibandingkan dengan proyek sebelumnya, komponen kanonik paling banyak dua,
  dan starter opener tanpa urutan adegan contoh (`references/opener-konsep.md`,
  `assets/starter-opener.html`).
- Contoh urutan tiap konsep adalah prinsip, bukan naskah: pembuka/penutup dan momen khas
  tidak disalin; palet, bentuk, dan properti diturunkan dari brand, tiap warna menyebut
  sumbernya.
- Panduan animasi UI untuk app/SaaS, kamera yang mengikuti klik penting, dan foto dalam
  opener (foto user, generate lewat MCP, atau stok berlisensi).

**Tipografi, latar, render**
- Sorotan kata opsional; judul dan klaim tanpa titik otomatis.
- Latar tidak pernah statis; warna latar boleh berganti kapan dibutuhkan dengan pemicu
  terlihat. Grainy gradient dengan jaga-jaga encode. Menu gaya render objek.

**Explainer**
- Enam gaya: aksi kontinu, kartun kolase, jurnalisme visual, katalog putih, sketsa vintage,
  dan kartun panggung (`references/explainer.md`, `references/kartun-panggung.md`).

**After Effects**
- Dibangun langsung lewat bridge/MCP Higgsfield (`references/ae-bridge-higgsfield.md`,
  `scripts/ae/bridge/`).

**Alat kerja**
- Verifikasi visual per detik kunci (`scripts/snap.mjs`), ekspor MP4
  (`scripts/export-frames.mjs`), pemotong jeda VO (`scripts/vo-pauses.html`).
