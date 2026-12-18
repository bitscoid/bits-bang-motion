# Changelog

## 1.22.1 — 2026-12-18

**Install and packaging hygiene**

- Plugin manifests (`plugin.json`, `marketplace.json`) updated: version 1.22.1,
  description/keywords match the current scope (kinetic typography default +
  explainer, Three.js required, no starters/openers).
- README install section: layout no longer lists removed `assets/`; manual clone
  uses HTTPS; shared rules dependency on `bits-video-produksi` documented.
- `.gitignore` adds `.env`.
- README install matrix for opencode CLI, Claude Code (plugin + manual), Codex CLI,
  Gemini CLI/Cursor/other agents, and GitHub update commands; CI smoke test added
  (`tests/smoke.py` + `.github/workflows/ci.yml`).

## 1.22.0 — 2026-12-18

**English docs, no starters, kinetic-typography default, Three.js + type gates**

- All skill documents are now English (user communication and delivery summary
  stay Indonesian, like the other three BITS skills). `README.md` and
  `CHANGELOG.md` were already English.
- **Starters deleted** (`assets/starter-*.html`, 7 files) and the opener concept
  catalogue removed; the agent builds each film from the architecture and the
  topic instead of swapping text in a starter rig. The six old explainer style
  names are now examples, not a menu; visual direction is composed from axes
  (`bits-video-produksi: references/aturan-bersama.md` §14 +
  `references/gaya-explainers.md`).
- **Job types narrowed to two, kinetic typography by default**: opener/promo,
  bumper/ident, intro/outro and title/lower-third are removed from the skill
  (and from the shared §13); only kinetic typography (default) and explainer
  remain, both served by every BITS skill.
- **Three.js is mandatory and gated**: `qc/three_gate.py` fails until
  `index.html` loads Three.js and builds a real scene (`THREE.WebGLRenderer` /
  `THREE.Scene` / `THREE.PerspectiveCamera`); comments do not count.
- **Type preset is required and gated**: `qc/type_gate.py` + `qc/type-presets.json`
  (same eight registers/data as the other skills; `playful-bold` uses Quicksand
  instead of the Baloo alias). Set `window.BITS_TYPE_PRESET` in `index.html`;
  `custom` + `window.BITS_TYPE_CUSTOM` stays valid.
- Gate parity: `qc/sync_gate.py`, `qc/geometry_gate.py`, `qc/type_gate.py`,
  `qc/three_gate.py`, `qc/safe_band.py`, `qc/cek.py`, `qc/sync-cases.json` — same
  contract as motion/remotion/hyperframes.
- Shared support scripts aligned across the four skills (TTS, ASR, image-gen,
  music, chip-centring, vo-pauses, kepala-ekspresi, make-cues).
- New `references/kurva-gerak.md` (curves per role, velocity continuity, carrier
  contract, review flags) — the CRAFT counterpart in the other skills.

## 1.21.0 — 2026-12-18

**QC halaman jadi: `qc/sync_gate.py` + `qc/geometry_gate.py`**

- `sync_gate.py` membuka `index.html` di headless browser dan membuktikan tiap
  kata kunci terlihat di detiknya (`t_vo + vo_delay + 0,10`) dan tidak terlihat
  sebelumnya (`−0,15`) — `seek()` lewat `window.OPENER.seek` dua kali + satu
  rAF (reprint wajah kartu ikut; pola flip dengan `rotationY` > 90° dihitung
  tidak terlihat). `vo_delay` dibaca dari `audio/cues.js` /
  `audio/words.json` / `window.CUES`. Kasus di `qc/sync-cases.json`; kosong →
  gate menolak jalan. `--report` mencetak temuan tanpa gagal.
- `geometry_gate.py` memeriksa halaman yang sama: tepi 4%, kotak potret
  13/20/5, rail 55/88, garis baca 28%, title-safe 10% lanskap, cap height
  terukur per face+bobot (canvas `measureText`, bukan 0,72 angkaan), tabrakan
  cover >2% — kata per-kata (`.w`) digabung per baris; koordinat relatif
  `#stage` sehingga dunia kamera tidak menghasilkan temuan palsu.
  `--samples N`, `--deco "label,grain"`, `--report`.
- Referensi craft baru `references/kurva-gerak.md` (id): kurva per peran,
  kontinuitas kecepatan, kontrak carrier, bendera review — padanan
  `CRAFT.md` di Remotion/HyperFrames/motion; ditunjuk dari langkah build
  `SKILL.md`, tabel "Isi paket", dan README.
- `SKILL.md` 6d + checklist, "Isi paket", `references/voiceover.md` §5,
  `references/explainer.md` Penyerahan, dan README kini menyebut kedua gate;
  paritas dengan `qc/` Remotion (sync-gate/geometry-gate) dan HyperFrames
  (make_sync_probe/sync_gate/boxes).

## 1.20.1 — 2026-12-18

**Jenis pekerjaan jadi kosakata bersama (§13)**

- Enam jenis (explainer, kinetic typography, opener/promo, bumper, intro/outro,
  title/lower third) kini didefinisikan sekali di
  `bits-video-produksi: references/aturan-bersama.md` §13; tabel di skill ini
  menunjuk ke sana untuk nama + durasi lazim, kolom Resep tetap milik skill.
- Skill ini melayani keenam jenis; tiga skill lain hanya explainer + kinetic —
  perbedaan cakupan itu sekarang tertulis di tabel **Job types** masing-masing,
  bukan asumsi pembaca.
- Bagian **Di mana aturan tinggal** menunjuk `references/pembagian-aturan.md`
  (uji aturan masuk skill atau berkas bersama + peta aturan).

## 1.20.0 — 2026-12-18

**Seragam dengan tiga skill video lain (aturan bersama §1–3, §5)**

- **Spesifikasi tetap ditulis di SKILL.md** (orientasi + batas 60/300 dtk, 30 fps,
  durasi VO + 1 dtk lead-in + 1,5 dtk ekor, < 20 MB, loudness [−17,−14] LUFS).
  Batas durasi global sebelumnya tidak ada; tabel "Jenis pekerjaan" kini menyebut
  explainer 30–60 dtk untuk 9:16 dan 30–90 dtk untuk 16:9, bukan 30–90 dtk
  tanpa syarat.
- **Ekor disatukan ke 1,5 dtk.** `make-cues.mjs` menulis `CUES.dur` sudah berisi
  ekor, jadi halaman tidak menambah 0,6 dtk kedua di `DUR` — dua ekor membuat
  akhir film menggantung 2,1 dtk.
- **Template `publish.txt` mendapat blok `=== YouTube`** untuk build 16:9
  (sebelumnya hanya disebut sebagai catatan), dan kalimat "hanya dua hal di dalam
  blok platform" diperbaiki: baris `Judul:` memang bagian dari blok YouTube.
- **`qc/` kini berisi gate yang membaca berkas, bukan timeline:**
  `safe_band.py` (kotak aman 9:16/16:9), `cek.py` (blackdetect + freezedetect +
  loudness/true peak dari MP4), `cues_gate.py` (urutan waktu kata di
  `audio/cues.js`, tanpa tumpang tindih, ekor = `CUES.dur`). Gate ini wajib
  dijalankan sebelum `publish.txt` ditulis.
- **Larangan pecah workflow ke subagent + vision routing** ditambahkan, sama
  dengan tiga skill lain; catatan "vision bukan bukti akhir" tetap.
- Path absolut dihapus dari dokumen dan skrip: `~/.hermes/keys`,
  `os.path.expanduser`, nama skill + referensi (`bits-video-produksi:
  references/...`), dan perintah repo BITS relatif. Skill kini bisa dipasang di
  mesin mana pun tanpa menunjuk lokasi di mesin ini.
- `snap.mjs` menyebut 30 fps (bukan 60), `tts-gemini.py` memakai
  `os.path.expanduser`, dan layout proyek memuat `work/` + `cues.js` di `audio/`.

## 1.19.1 — 2026-12-07

**Perbaikan sinkronisasi dan kebersihan**
- Daftar gaya explainer kini konsisten enam di mana-mana: SKILL.md langkah 0/tabel paket, `plugin.json`,
  dan `marketplace.json` sebelumnya masih "lima"/"five" sejak kartun panggung masuk di 1.17.0.
- "Jebakan yang sudah memakan korban" tinggal satu sumber: entri yang hanya ada di SKILL.md dipindah
  ke `references/techniques.md` §10; SKILL.md, `voiceover.md`, dan `explainer.md` kini hanya menunjuk.
- Aturan encode < 20 MB selaras §7d/§10: crf tertinggi yang lolos 20 MB dengan grain masih terlihat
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
