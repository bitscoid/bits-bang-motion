---
name: bits-bang-motion
description: Membangun motion graphic sinematik di browser (promo video, opener, intro, bumper, kinetic typography, explainer/video penjelasan bergambar 9:16 atau 16:9) memakai HTML + CSS + GSAP (+ Three.js bila perlu), dengan hasil yang bergerak seperti video sungguhan — bukan slide presentasi. Setiap produksi menyerahkan MP4 di `output/<slug>.mp4` (30 fps, < 20 MB) plus `output/publish.txt`; `index.html` diserahkan sebagai sumber yang bisa dibuka. Gunakan skill ini setiap kali user meminta "video promo", "opener", "intro animasi", "motion graphic", "bumper", "kinetic typography", "animasi teks sinematik", "explainer", "video penjelasan" (jurnalisme visual, kartun edukasi, kolase), atau menunjukkan referensi video promosi/explainer dan ingin dibuatkan versi web-nya — bahkan bila mereka tidak menyebut kata "motion graphic" secara eksplisit. Juga gunakan bila user mengeluh hasil animasi web "seperti PPT/presentasi" dan ingin lebih sinematik, atau ingin merender animasi web menjadi file video MP4, atau ingin explainer kartun/animasi dibangun LANGSUNG di After Effects lewat bridge/MCP Higgsfield.
license: MIT
metadata:
  author: BITS
  author_url: https://github.com/bitscoid
  version: "1.21.0"
  updated: "2026-12-18"
  homepage: https://github.com/bitscoid/bits-bang-motion
---

# BITS Bang Motion — motion graphic web yang bukan PPT

**v1.19.0 · MIT · [BITS](https://github.com/bitscoid/bits-bang-motion).** Turunan dari
[Bang Motion](https://github.com/bangtutorial/bang-motion) v1.19.0 oleh Bang Tutorial —
lihat `NOTICE` untuk atribusi aslinya. Riwayat perubahan di `CHANGELOG.md`;
cara pasang di `README.md`.

Skill ini untuk AI coding agent apa pun (format Agent Skills terbuka).
Isinya hukum dan resep untuk motion graphic yang bergerak seperti video, bukan
presentasi — patuhi sebelum menulis kode.

## Di mana aturan tinggal

Dua rumah, satu uji. Aturan yang bisa dilanggar mesin apa pun, angkanya sama di semua mesin, dan bisa dibuktikan tanpa membuka kode render tinggal di `bits-video-produksi: references/aturan-bersama.md`; skill ini menunjuk, tidak menyalin. Sisanya — mesin, bentuk kode, nama skrip, jebakan library, resep per jenis — tinggal di sini. Ujinya dan peta lengkapnya: `bits-video-produksi: references/pembagian-aturan.md`.

## Never split this workflow across agents

Execute every stage in one session: concept, script, assets, sync, render, QC.
Do not hand a stage to a subagent, task tool, or another agent — the cue table,
the timeline, and the QC numbers have to stay in the same context. On an
orchestrated host, this workflow is the orchestrator's own work, not a delegated
task. The one exception is looking at an image: if the main model cannot see it,
delegate that single call and keep every decision it informs.

## Vision routing

Asset analysis, reference-frame reading, and QC contact sheets all need the
model to open an image. Route the call by what the model can actually do.

1. **Try it directly first.** The main session reads the image itself. Most runs
   stop here.
2. **Recognise the failure.** Empty `content` with no tool calls, a reply saying
   it cannot see the image, or a placeholder such as `[image omitted: ...]` all
   mean *no vision* — whatever the model list claims.
3. **Then delegate once.** Hand that single image call to the `vision` subagent
   and use its text answer. Do not pick a model yourself and do not retry the
   main model.
4. **Never loop.** One direct attempt, one delegated attempt. If both fail, ask
   the user for a text description.
5. **Vision is not final proof for large text.** A vision model can misread big
   type while the pixels are right (measured: a board reported as "TERDEKAT"
   with a correct DOM box). Final proof is a pixel count of the text colour in
   the coordinate band (`scripts/chip-centring.py`), not the model's word.

What stays in the main session: writing, timing, scene code, rendering, and
every QC number. A subagent returns a *description*; the decisions built on it
are still yours.

## Struktur proyek — satu bentuk untuk semua film

Setiap proyek mengikuti workflow BITS `struktur-proyek-video.md`. Ringkasnya:

```
<slug>/
  index.html | render.py     kode
  script.txt                 naskah (bukan naskah.txt)
  audio/                     voiceover.wav, music.wav, words.json, cues.js
  assets/                    font, gambar, bahan
  output/                    SATU-SATUNYA tempat <slug>.mp4 dan publish.txt
  qc/                        skrip pemeriksa (salin dari qc/ skill ini)
  work/                      berkas antara; aman dihapus
```

Aturan bentuk lengkap ada di `bits-video-produksi: references/aturan-bersama.md` §1–3; angka di skill ini ringkasannya, dan berkas itu yang menang bila berbeda.

`output/` satu-satunya tempat film jadi berada. Penjadwal tayang, penghitung video, dan pemeriksa
kelengkapan tidak membaca tempat lain. Nama berkas berbahasa Inggris huruf kecil: `voiceover.wav`,
`script.txt`.

Bentuk slug, panjangnya, dan aturan "selalu folder baru, jangan pakai ulang proyek lama" adalah
aturan BITS, bukan aturan skill ini: `bits-video-produksi: references/aturan-bersama.md` §9.
Baca sebelum membuat folder proyek — di situ juga ada yang harus dilakukan bila folder mirip
sudah ada.

## Prasyarat — hanya browser

Deliverable wajib: **MP4** di `output/<slug>.mp4` (30 fps, < 20 MB) plus
`output/publish.txt`. `index.html` tetap diserahkan sebagai sumber yang bisa
dibuka — untuk menonton, men-scrub, dan merevisi, bukan sebagai hasil akhir.
Karena MP4 wajib, Node + puppeteer + ffmpeg **juga wajib**, bukan opsional:
`scripts/export-frames.mjs` merender frame, ffmpeg menggabungkan dan memux
audio. Kalau salah satunya tidak ada, itu blocker: minta user memasangnya
(`winget install Gyan.FFmpeg` / `brew install ffmpeg`, lalu `npm i` untuk
puppeteer) — jangan menyerahkan rekam layar sebagai MP4 final, karena bisa
drop frame. `index.html` tetap harus bisa ditonton tanpa `npm install`.

**ffmpeg wajib karena MP4 wajib.** Cek dulu (`ffmpeg -version`); bila tidak ada,
pasang dulu — tanpa ffmpeg tidak ada deliverable. Alat kerja lain tetap punya
jalur tanpa ffmpeg:

| Kebutuhan | Dengan ffmpeg | Tanpa ffmpeg |
|---|---|---|
| Sinkron VO (batas kalimat/paragraf) | `silencedetect` | `scripts/vo-pauses.html` — buka di browser, pilih audio, salin `SEG`/`PARA`; hasilnya sama persis (Web Audio, tanpa instal) |
| Durasi/format audio | `ffprobe` | angka `DUR` dari vo-pauses.html; browser memutar wav/mp3/m4a/ogg langsung |
| Export MP4 | **wajib**: gabung PNG dari `export-frames.mjs`, mux audio, encode < 20 MB | tidak ada MP4 → blocker; minta user memasang ffmpeg (`winget install Gyan.FFmpeg` / `brew install ffmpeg`) |
| Mempelajari video referensi (ekstrak frame) | `fps=` + `tile=` | minta user mengirim screenshot di detik kunci, atau buka videonya di browser dan potret pada detik tertentu |

Tanpa ffmpeg alur kerja tetap bisa berjalan sampai sinkron VO; yang berhenti
hanya penyerahan.

## Spesifikasi tetap

| Parameter | Nilai |
|---|---|
| Orientasi + batas (`MAX_DUR`) | **9:16 `1080×1920` → 60 dtk** (Reels/TikTok/Shorts) · **16:9 `1920×1080` → 300 dtk** (YouTube). Tanpa referensi dan tanpa jawaban user → **9:16**. 16:9 hanya bila user menyebutnya |
| Durasi | VO + ~1 dtk lead-in + ~1,5 dtk ekor, dibulatkan ke atas. Ekor sudah dihitung di `CUES.dur`; jangan menambah ekor kedua di halaman |
| Frame rate | 30 fps konstan; jumlah frame = durasi × 30 |
| Format | MP4, H.264 (high) + AAC stereo |
| Ukuran berkas | **< 20 MB wajib** (CEO BITS 5 Des 2026) — resep encode di checklist bawah |
| Loudness | campuran jadi I ∈ [−17, −14] LUFS, true peak ≤ −1 dBTP. Diukur dari MP4 jadi (`qc/cek.py`), bukan dari jalur VO |

Angka di atas adalah ringkasan `bits-video-produksi: references/aturan-bersama.md`
§2–3; berkas itu yang menang bila berbeda.

## Player — tidak ada, autoplay, loop

Default deliverable: **tanpa panel/player apa pun di layar**, langsung
memutar saat dibuka, dan mengulang dari awal saat selesai (`onComplete →
play(0)`; bila ada suara, audio ikut diulang). Kontrol tersembunyi: R ulang,
Space jeda. Panel scrub/jam hanya muncul dengan `?debug=1` (alat review),
dan `?clean=1` menahan autoplay untuk export. Ada suara? Coba `play()`
langsung; bila diblokir browser, tahan di frame 0 dan mulai pada klik
pertama — tanpa teks "ketuk untuk mulai". Ini sudah tertanam di kedua
starter.

## Larangan struktural — uji PPT yang bisa diperiksa mekanis

Model lain (dan kamu, bila lelah) akan jatuh ke pola ini walau sudah membaca
hukum di bawah. Sebelum menyerahkan, cek KODE, bukan perasaan:

1. `grep -c "class=\"scene\"\|<section" index.html` — bila ≥ 3 adegan
   berupa `<section>` yang dinyalakan-dimatikan dengan `autoAlpha`/opacity
   → itu slide deck. Adegan harus berganti karena DUNIA/KAMERA bergerak
   (kamera bergerak, whip ke sudut lain, push-through, latar berganti),
   bukan karena section di-fade. Pengecualian yang sah: **kartun panggung**
   (`references/kartun-panggung.md`) memakai cut/geser 96 px horizontal / 72 px
   vertikal antar panggung
   — boleh, karena tiap panggung hidup penuh (≥10 benda beraksi), bukan
   gambar diam yang di-fade.
2. Ada benang merah visual yang bertahan: satu subjek (aksi kontinu) ATAU
   satu dunia kolase/kertas/putih yang disusuri kamera (kartun, foto,
   katalog, sketsa). Foto full-bleed berganti-ganti tanpa dunia bersama →
   PPT. Satu gambar + satu kalimat per adegan, berganti tiap adegan →
   tetap slideshow walau kameranya bergerak: tiap adegan 3–5 elemen yang
   masuk bertahap per frasa (explainer.md "Satu adegan = 3–5 elemen").
3. Per adegan hitung node teks: eyebrow/kicker + judul + body/kredit = 3
   tingkat → PPT. Maksimum dua: satu angka/kalimat besar + satu label dunia.
   Kicker/eyebrow adegan ("01 — FITUR", "02 — DAPUR") DILARANG — nomor
   langkah & judul step tidak boleh digambar di frame (CEO BITS 6 Des 2026,
   hasil lebih profesional dan modern). Juga BUKAN nama kanal/kategori
   (\"BITS Style\", \"Perawatan Baju\"): teks identitas dilarang di dalam frame
   (CEO 30 Nov, aturan bits-video-produksi). Frame hanya berisi konten dunia
   adegan.
   Dokumen/stempel/blok tanggal berisi ≤ 3 baris pendek dihitung objek,
   bukan tingkat teks.
4. Ken Burns (scale 1.0→1.05 pada foto) sebagai satu-satunya gerak → PPT.
   Gerak tiap detik harus datang dari BAHASA GERAK LATAR yang dipilih di
   style brief dari menu `techniques.md` §7c (kamera bernapas di latar
   bertekstur, gradien berpindah, blob mengambang, grain hidup, sapuan
   cahaya per segmen, bentuk besar berputar lambat, partikel naik, grid
   bernapas, teks hantu bergeser, Ken Burns + parallax…). Batang/garis/
   potongan yang melintas ke samping ("lane", "range", "streak", hujan
   partikel horizontal) SUDAH dipakai dua proyek berturut-turut dengan nama
   berbeda — itu bukan default; hanya bila tema memang kecepatan/aliran,
   dan tidak boleh dua proyek berturut-turut.
5. Transisi hanya fade + scale bump + light leak di semua cut → template PPT.
   Whip ke sudut lain, cut ke instrumen (peta/speedometer/profil), push-through.
6. Explainer dimulai dari starter GAYANYA: `starter-explainer-kartun`,
   `-jurnalisme`, `-katalog`, `-sketsa` (mode kolase: kamera menyusuri aset
   diam), `starter-explainer` (aksi kontinu: dunia mengalir), atau
   `starter-explainer-panggung` (kartun panggung: satu panggung per adegan,
   rig sendi, kamera hanya di dalam panggung). Yang kolase satu rig; yang
   panggung rignya lain. BUKAN dari `assets/starter-opener.html`
   (opener teks), dan bukan dari nol.

7. **Miniatur adalah slide.** Kamera zoom < 1,08 sehingga rumah sebesar ibu
   jari dan tanah kosong mengisi separuh layar → PPT walau semua bergerak.
   Dunia dipecah jadi panggung seukuran frame, bukan satu peta besar yang
   dijelajahi (`kartun-panggung.md` Hukum 1).

8. **Kerangka template (opener/promo).** Cek rundown dan kode: adegan pertama
   berupa teks yang diperbesar lalu keluar ke kiri; tiga tile/kartu fitur
   sejajar; kotak input/searchbar yang diketik; urutan hook → fitur → fitur →
   janji → logo → CTA. Dua atau lebih tanpa tuntutan konsep → template, walau
   kulitnya baru. Pilih ulang kerangka dari `references/opener-konsep.md`.

Gagal satu poin saja → rombak sebelum ditunjukkan ke user.

## Jenis pekerjaan yang dicakup

Skill ini untuk motion graphic web secara UMUM. Explainer hanya salah satu
jenis — ia punya dokumen sendiri karena strukturnya beda, bukan karena ia
yang utama.

Daftar enam jenis dan angka durasi lazimnya adalah kosakata BITS yang sama di
empat skill (`bits-video-produksi: references/aturan-bersama.md` §13). Tiga skill
lain hanya melayani explainer + kinetic typography; empat jenis tanpa VO di bawah
ini hanya punya jalur di sini. Kolom Resep milik skill ini.

Taksonomi enam gaya explainer dan sepuluh arah gaya visual juga kosakata
bersama (`bits-video-produksi: references/aturan-bersama.md` §14); skill ini
yang memuat starter dan resep teknisnya (`references/gaya-explainers.md`,
`references/explainer.md`).

Batas durasi sama dengan tiga skill lain (`bits-video-produksi:
references/aturan-bersama.md` §2): **9:16 maks 60 dtk, 16:9 maks 300 dtk**,
mengikuti voiceover (VO + ~1 dtk lead-in + ~1,5 dtk ekor, dibulatkan ke atas).
Kolom "Durasi lazim" di bawah adalah rentang nyaman per jenis, bukan batas;
angka di atasnya hanya bila user menyebut angkanya sendiri.

Starter dinamai menurut kategorinya: `starter-opener.html` untuk opener, promo,
bumper, intro, dan kinetic typography; `starter-explainer-*.html` untuk explainer,
dengan akhiran mode/gaya (`-kartun`, `-jurnalisme`, `-katalog`, `-sketsa` = kolase;
tanpa akhiran = aksi kontinu; `-panggung` = kartun panggung). Kartun panggung adalah
mode explainer (gaya 6), bukan kategori sendiri: tujuannya tetap menjelaskan dengan
VO, yang berbeda hanya cara produksinya.

| Jenis | Durasi lazim | Ciri | Resep |
|---|---|---|---|
| Opener / promo produk | 25–40 dtk | satu konsep dari menu (kerangka lahir dari produk, bukan urutan baku), satu momen istimewa, penutup brand | `references/opener-konsep.md` + alur kerja di bawah + `references/techniques.md` |
| Bumper / ident / logo sting | 3–8 dtk | logo build-on, satu gerak tanda tangan, selesai sebelum penonton sadar | `techniques.md` (logo build-on, light leak) |
| Intro / outro kanal | 5–12 dtk | nama kanal + tanda tangan gerak yang sama tiap episode | alur kerja di bawah |
| Kinetic typography / lirik | 15–60 dtk | teks adalah subjek; split per kata/huruf; ritme mengikuti audio | `techniques.md` (split + blur berarah, pan 3D per kata) |
| Title / lower third / bumper segmen | 2–6 dtk | elemen kecil di atas footage, masuk-keluar bersih, latar transparan | `techniques.md` |
| Explainer / video penjelasan | 30–60 dtk (9:16) / 30–90 dtk (16:9) | fakta bersumber, entitas tampil, sudut pandang berganti, enam gaya | `references/explainer.md` + starter per gaya |

## Explainer dan karakter: baca sebelum menentukan shot

Untuk explainer kartun edukasi flat berkarakter (gaya keenam, **kartun
panggung**), atau revisi yang terasa seperti slideshow/miniatur, baca
`references/kartun-panggung.md`: satu panggung per adegan, zoom 1,08–1,95,
kontinu di dalam panggung dan cut/geser 96 px di antaranya, rig sendi dengan
transform manual, nol caption, palet flat cerah. Bedakan kalimat, beat visual,
framing, dan pergantian panggung. Untuk membangunnya langsung di After Effects, baca
`references/ae-bridge-higgsfield.md`. Pedoman khusus explainer ini memperjelas
aturan opener di bawah; contoh font, jumlah scene, dan efek bukan resep universal.

## Hukum #1 — Ini video, bukan slide

Penyakit paling umum: model menyusun adegan seperti slide — judul + sub-judul
+ body copy + deretan badge. Itu langsung terbaca "PPT" dan akan ditolak.

Aturan kerasnya:

- **Untuk opener: satu kalimat pendek + maksimal satu objek utama per adegan.** Tidak ada
  kicker ("01 — FITUR"), sub-judul, paragraf keterangan, chip/badge fitur,
  atau metadata teknis (nama package, URL panjang). Chip, tombol, dan label yang
  merupakan bagian UI produk yang sedang dipakai tidak termasuk.
- **Informasi baru = respons visual baru.** Pada explainer, ubah keadaan/aksi
  di dunia yang sama bila masih berhubungan; pergantian kalimat tidak wajib mengganti shot.
- **Daftar poin diganti visual, bukan otomatis tiga tile.** Pilih cara dari
  menu fitur di `references/opener-konsep.md` (satu fitur didemokan, kata
  berganti, objek bertransformasi, kartu dikocok, grid tile…); dua opener
  berturut-turut tidak memakai cara yang sama.
- **Adegan harus hidup.** Kamera boleh menetap saat objek membawa aksi.
  Gerakkan kamera untuk mengikuti atau mengungkap sesuatu; jangan mengandalkan
  teks fade/slide di atas latar diam, atau pan/zoom berulang di semua segmen.
- **"Zoom in-out" = ukuran shot, bukan napas kamera.** Bila video terasa statis atau
  user meminta zoom, kamera mendekat ke elemen yang sedang bercerita (medium close-up
  / close-up) lalu mundur ke wide mengikuti ketukan isi; napas beberapa persen hampir
  tak terlihat (`techniques.md` §3b).

Baca `references/anti-ppt.md` SEBELUM mendesain adegan — berisi daftar
pelanggaran nyata beserta perbaikannya.

## Hukum #2 — Deterministik atau mati

Tidak ada satu baris pun yang membaca jam sistem. Semua visual adalah fungsi
murni dari `tl.time()` (waktu timeline GSAP): spektrum, angka berjalan,
partikel, getar kamera (sinus frekuensi tinggi, bukan `Math.random()`),
posisi objek yang "mengalir" (tween JARAK, bukan akumulasi kecepatan per
frame). Konsekuensinya: scrub akurat seperti timeline After Effects, dan
render frame-by-frame ke MP4 menghasilkan gambar identik setiap kali.

## Hukum #3 — Gaya lahir dari tema, bukan dari starter, bukan dari referensi

Kegagalan yang umum: opener untuk produk lain keluar dengan kulit PERSIS
opener produk sebelumnya — gelap, aksen biru, glow, nebula, font yang sama —
karena model mengambil gayanya dari starter. Animasinya bisa bagus, tetap
gagal: opener adalah wajah produk, dan dua produk tidak boleh berwajah sama.

1. **Style brief dulu, kode belakangan.** Sebelum menyentuh starter, tulis
   enam baris ini dan tunjukkan ke user bersama rundown adegan:
   - tema/produk + tiga kata sifat perasaan yang ingin ditinggalkan;
   - **konsep & sidik jari struktur** (opener/promo): tiga kandidat konsep dari
     `references/opener-konsep.md`, satu dipilih dengan alasan dari produk, lalu
     `konsep · jumlah adegan · objek utama tiap adegan · pembuka · penutup`;
   - palet: satu warna utama DARI brand/tema (logo, ikon aplikasi, situs,
     kemasan), satu warna latar, satu aksen — sebutkan hex DAN sumber tiap
     warna; warna yang bukan dari brand ditulis "turunan: alasan";
   - font display yang punya karakter sesuai perasaan itu + font pendamping:
     mulai dari delapan register di `references/type-presets.md`; bila tidak ada
     yang cocok, pilih keluarga lain dan sebutkan alasannya. Tidak ada daftar
     font terlarang. Pengecualian:
     konsep klaim → cara → hasil memakai font UI produk sendiri
     (`references/opener-konsep.md`);
   - **font selalu diunduh dari Google Fonts ke `assets/fonts/` proyek.** Tidak ada
     font yang dibaca dari mesin dan tidak ada font bawaan skill. Setiap keluarga
     yang dipakai diunduh sekali, disimpan di folder proyek, lalu dirujuk dari sana
     (`@font-face` untuk jalur browser, path berkas untuk jalur PIL) sehingga render
     sama di mesin mana pun. Unduh dari `github.com/google/fonts/raw/main/ofl/<famili>/`,
     lalu pastikan berkasnya lebih dari 10 KB — di bawah itu berarti halaman error,
     bukan font. Jangan pernah memakai `src: local(...)` atau font yang hanya kebetulan
     terpasang;
   - penekanan teks: tanpa sorotan kata, atau satu bentuk sorotan (sebutkan) —
     sorotan kata OPSIONAL, bukan bawaan setiap opener;
   - bahasa latar per segmen: satu arah dari tabel "Arah gaya" untuk semua,
     atau rencana pergantian (segmen mana ganti, ke apa, kenapa, dipicu apa);
   - tanda tangan gerak: satu jenis gerak yang diulang sebagai identitas
     (wipe objek, roll 3D per kata, kertas terbang, garis yang menggambar,
     blok warna menabrak tepi…);
   - gerak latar: satu bahasa dari menu `techniques.md` §7c — bukan hal yang
     sama dengan tanda tangan gerak, dan bukan otomatis "benda melintas";
   - permukaan latar: dari menu §7d (gradien/cahaya/tekstur/grainy gradient,
     ≥ 2 lapis) — bukan flat;
   - gaya render objek: satu keluarga dari menu `techniques.md` §7e (flat, clay,
     glossy, kaca, isometrik, realistis, garis neon…);
   - aset foto (bila konsep memakai foto orang/tempat/produk): sumbernya — foto
     user, generate lewat `scripts/image-gen.py`, atau stok berlisensi —
     DITANYAKAN ke user, plus daftar shot per babak (`references/opener-konsep.md`
     "Foto dalam opener");
   - transisi: tentukan batas mana yang memerlukan efek dan mana yang cukup cut;
     pilih dari menu §4c sesuai konteks, bukan wajib dua jenis atau wajib 3D;
   - satu momen istimewa (di mana efek termahal dipakai, sekali).
2. **Starter adalah arsitektur, bukan gaya.** Warna abu-abu, font sistem,
   dan latar WebGL di `assets/starter-opener.html` adalah PLACEHOLDER. Kalau salah
   satunya masih terlihat di hasil, gaya belum diturunkan. Latar WebGL
   (nebula, debu, grid, bloom) hanya satu bahasa latar dari delapan;
   matikan bila arah gayanya lain.
3. **Referensi = ritme, bukan kulit.** Dari video referensi ambil: durasi per
   shot, jenis transisi, hierarki atensi, energi, bahasa gerak. JANGAN ambil:
   palet, font, tekstur, tata letak, bentuk ornamen, kalimat, urutan adegan,
   dan momen unik (pembuka/penutup khas, gimmick satu kali). "Buatkan
   seperti ini" berarti "seenergik ini", bukan "berwarna seperti ini";
   "pakai style X" berarti kulit dan bahasa gerak X, bukan adegan X. Contoh
   urutan di `references/opener-konsep.md` diperlakukan sama: prinsip, bukan
   naskah (Hukum kerangka #7).
   Menjiplak kulit referensi = pelanggaran, walau user yang menyodorkannya —
   sebutkan itu satu kalimat lalu tawarkan versi yang lahir dari tema.
4. **Berbeda dari proyek sebelumnya — kulit DAN kerangka.** Dua produk berbeda harus berbeda di
   minimal tiga dari empat: palet, font, bahasa latar, tanda tangan gerak —
   termasuk bentuk sorotan kata bila dipakai (pill + bintang milik satu
   proyek tidak boleh muncul lagi di proyek lain). Kerangkanya juga: konsep
   berbeda, atau ≥ 3 dari 5 elemen sidik jari struktur berbeda
   (`references/opener-konsep.md`). Warna baru di atas urutan adegan lama
   tetap template.
   Jangan membuka folder proyek lama untuk "contoh" — yang boleh diwarisi
   hanya aturan di skill ini.
5. **Latar mengikuti tema — gelap bukan bawaan (default, bukan syarat).** Tanpa arahan ini semua opener cenderung
   keluar gelap dengan nebula karena starter dan contoh-contohnya gelap. Latar mengikuti
   tema: gradien terang, warna lembut, blok warna, kertas, foto, atau gelap
   — tabel "Arah gaya" punya sepuluh pilihan dan sebagian besar tidak gelap.
   Contoh-contoh di skill ini (kertas terang, nebula) hanya contoh, bukan
   templat yang dikunci.
   **Latar tidak pernah statis.** Selalu ada gerak latar (§7c), dan warna
   latar BOLEH berganti kapan pun dibutuhkan: mood/topik segmen berubah
   (masuk ke produk, masalah → solusi, klaim → CTA), brand warna-warni
   menuntut ritme warna, atau aksi di layar memang mengubahnya (toggle
   dinyalakan, benda menutup lensa, ikon membesar memenuhi frame). Yang
   dijaga hanya dua: pergantian punya pemicu yang terlihat (wipe, benda, aksi
   UI, push ke bidang warna, cut di ketukan) — bukan cross-fade tanpa sebab
   yang terasa "ganti slide" — dan latar tidak dibiarkan satu warna diam
   hanya karena tidak pernah dipertimbangkan. Rencananya ditulis di style brief.
6. **Bebas berekspresi.** Hukum-hukum di sini mengunci STRUKTUR (bukan
   slide), KONTRAS (teks terbaca), dan KEBARUAN (tidak mengulang proyek
   lain) — bukan ekspresi. Gradien kaya, cahaya, 3D, kedalaman, tekstur,
   warna berani dianjurkan bila cocok dengan tema. Yang dilarang hanya
   mengambil default termurah dan mengulanginya: balok datar menyapu, garis
   melintas, latar flat, kulit proyek lain. Kalau dua pilihan sama-sama
   memenuhi hukum, pilih yang lebih berani.
7. **Yang boleh sama di semua pekerjaan:** hukum anti-PPT, rig kamera,
   determinisme, ritme masuk-keluar asimetris, ukuran teks minimum.

### Arah gaya (pilih satu; boleh memadukan dua dengan sadar)

| Arah | Latar | Tipografi | Gerak khas | Cocok untuk |
|---|---|---|---|---|
| Sinematik gelap | gradasi nyaris hitam, partikel/nebula WebGL, bloom hanya di objek | grotesk tebal bersih | push-through, cahaya di depan lensa | alat kreatif, gaming, teknologi |
| Poster color-block | bidang warna solid besar berganti tiap adegan, tanpa gradasi | display sangat tebal, huruf raksasa terpotong tepi | wipe blok, teks menabrak tepi frame | app konsumen, musik, event |
| Editorial terang | putih/krem, ruang kosong luas, garis tipis | serif display + grotesk kecil | geser halus, garis menggambar, kamera tenang | produktivitas, finansial, SaaS |
| Kertas & cetak | tekstur kertas, potongan kolase, stempel, selotip | tulisan tangan + serif | benda terbang lalu mendarat, sudut miring | edukasi, komunitas, kuliner |
| Retro / analog | warna pudar, grain, garis scan, bingkai VHS | geometris 70–90-an | glitch terkendali, zoom kasar, freeze | nostalgia, musik, hiburan |
| Brutalis mono | hitam-putih, grid keras, kotak bergaris | monospace + kondensasi | cut keras, blok bergeser, kursor berkedip | developer tools, teknis |
| Pastel ceria | pastel bertumpuk, bentuk bulat besar | rounded sans tebal | mantul elastis, bentuk mekar | anak, kesehatan, lifestyle |
| Mewah gelap | hitam + emas/perunggu, bayangan lembut, kilau | serif tinggi berspasi lebar | gerak lambat, sinar menyapu, kedalaman | fashion, otomotif, properti |
| Flat pop berfoto | netral terang bergantian dengan medan warna brand user yang solid; bentuk flat dan stiker turunan geometri logo user + ilustrasi 3D lembut | sans geometris membulat tebal + kata raksasa terpotong tepi | foto orang potongan pop dari bawah, stiker meletup elastis, medan warna menyapu/snap di ketukan | app konsumen, fintech, e-commerce, brand anak muda |
| Grainy gradient | dasar gelap/warna dalam; bentuk bergradien jenuh 2–3 warna yang bercahaya dari dalam; butiran halus di seluruh frame | grotesk bersih kecil, atau display tebal minimal | lapisan bentuk membuka/berputar pelan, kamera menembus lubang bentuk, bola cahaya pemandu | tech, AI, musik, fintech, peluncuran kreatif |

Dua opener berturut-turut memakai baris tabel yang sama = tanda bahaya;
pilih baris lain atau padukan dua baris dengan cara yang belum dipakai.

## Hukum #4 — Teks hidup, latar tunduk

Dua opener dengan rig yang sama bisa berakhir sangat baik atau sangat buruk
hanya karena tipografi dan kontrasnya. Yang buruk: setiap judul KAPITAL
SEMUA bobot 800 di tengah, masuk dengan cara yang sama, di atas ladang cahaya
putih yang lebih terang daripada hurufnya. Yang baik: sentence case bobot
500, penekanan pada kata kunci (mis. pill + bintang — itu tanda tangan
satu proyek, bukan aturan; sorotan kata sendiri opsional), tanda baca
hanya bila perlu, ukuran/arah/
posisi bergantian, latar tenang di bawah teks, latar berganti mengikuti
segmen. Resep lengkap dengan kode: `techniques.md`
bagian 1 dan 1b. Ringkasnya:

- Sentence case bobot 500–600. Kapital-tebal hanya untuk satu adegan penekanan.
- Judul, klaim, dan frase pendek DEFAULT TANPA TITIK — terutama frase ≤ 4 kata
  dan kalimat satu baris. Tanda baca hanya bila mengubah arti atau irama: `?`
  untuk pertanyaan sungguhan, titik untuk gaya dua kalimat pendek berturut-turut
  yang disengaja, `!` sangat jarang. Gaya tanda baca diputuskan sekali di style
  brief dan konsisten; bila dipakai, ia elemen terpisah yang muncul terakhir.
- Sorotan kata (pill, garis bawah, marker, kotak, warna, coret) OPSIONAL dan
  diputuskan di style brief. Tanpa sorotan pun kalimat tetap punya penekanan:
  kata per kata dari redup ke penuh, ukuran/bobot, jeda, atau objek (ikon,
  UI) yang berdiri di samping kata. Bila dipakai: satu bentuk per video,
  tidak wajib di setiap kalimat, berbeda dari proyek lain; ornamen hanya bila
  diturunkan dari bentuk brand.
- Dua adegan berturut-turut tidak boleh sama dalam ukuran, arah masuk, dan
  posisi teks.
- **Teks di dalam objek berbingkai** (label harga, tag gantung, stiker, kartu,
  tombol, chip, badge) rata TENGAH DUA ARAH — mendatar DAN tegak. Hanya tengah
  mendatar = teks terbaca melorot, sekelas salah letak. Satu baris: teks yang
  hampir selebar kotak membungkus jadi dua baris rata kiri begitu objeknya
  sedikit miring. Rapatkan `letter-spacing` lebih dulu, kecilkan sedikit bila
  masih perlu; jangan dibiarkan membungkus.
  - DOM: serahkan penengahan pada bingkainya — `display:flex; align-items:center;
    justify-content:center`. Jangan menggeser teks dengan `padding-top`,
    `translate`, atau angka tetap lain; itu menutupi gejala, bukan menyelesaikan.
  - PIL/skia (`render.py`): ukuran bingkai dan posisi teks dihitung dari TINTA
    huruf — `font.getbbox(ch, anchor="lm")` digabung per karakter — bukan dari
    tinggi baris font. Menusuk teks dengan angka tetap (`y + ukuran * 0.34`)
    DILARANG; hasilnya selalu melorot dan berubah tiap ukuran font.
  - Ukur dari PIKsel bingkai jadi, bukan dari kode: selisih titik tengah tinta
    vs titik tengah bingkai ≤ 2 px, sisa kiri/kanan dan atas/bawah sama
    (≤ 4 px). Buang sudut membulat dan 4 px tepi sebelum mengukur, kalau tidak
    garis bingkai ikut terhitung sebagai tinta. Untuk baris: `Range.getClientRects()`
    (satu rect = satu baris), selisih kiri-kanan ≤ 6 px. Bukan dinilai dengan mata
    — vision menyebut selisih 12 px "sudah tengah".
  - Alat siap pakai: `scripts/chip-centring.py <bingkai.png> x0 y0 x1 y1` (auto
    deteksi warna dasar, keluar kode 1 bila meleset) dan `ink_box()` di dalamnya
    untuk menggambar.
- Di KANTONG TEKS (bukan seluruh frame), latar harus GELAP (≤ 25 %
  luminance) atau TERANG (≥ 80 %), tidak pernah "ramai sedang". Di luar
  kantong, latar justru harus kaya: gradien, cahaya, tekstur (§7d) — flat
  satu warna ditolak. Elemen latar apa pun (partikel, bentuk,
  tekstur, garis): warna dari sisi gelap palet, opacity ≤ .35 di kantong
  teks, ≤ 40 elemen terang terlihat.
- Pertimbangkan selang-seling gelap–terang bila segmennya memang berganti
  mood; bukan kewajiban mekanis.

## Alur kerja

0. **Kenali jenisnya** (tabel "Jenis pekerjaan"). Explainer → buka
   `references/explainer.md` dan ikuti "Langkah nol" di sana: SATU
   pertanyaan berisi gaya (lima pilihan + rekomendasi), rasio, durasi,
   suara, plus pagar durasi. Jenis lain → lanjut; tanya hanya hal yang
   benar-benar tidak bisa diturunkan dari brief (rasio, durasi, ada
   musik/VO atau tidak), dalam satu pertanyaan.

   **VO dan musik latar adalah dua pertanyaan terpisah**, bukan satu daftar
   pilihan. Video bernarasi hampir selalu lebih baik dengan bed di bawahnya;
   sarankan musik **ya** sebagai default saat ada VO. VO "generate" hanya
   ditawarkan bila `GEMINI_API_KEY` ada — cek dulu, jangan menawarkan lalu
   jatuh diam-diam ke video bisu. Rinciannya di `references/explainer.md`
   ("Empat hal lain", "Batas nyata tiap pilihan").
0b. **Tulis style brief** (Hukum #3) dan tunjukkan bersama rundown. Tanpa
   style brief yang disetujui, jangan menyentuh kode. Kapan bertanya dan kapan
   langsung jalan mengikuti `bits-video-produksi: references/aturan-bersama.md` §10
   (persetujuan naskah sebelum TTS) — alasannya kuota TTS dan ASR ulang yang
   menggeser setiap timestamp.
0c. **Bila ada VO atau musik, baca `references/voiceover.md` sebelum menulis
   kode.** Urutannya mengikat: naskah disetujui → TTS/rekaman →
   `audio/voiceover.wav` → `scripts/asr-words.py` → **cek ejaan vs `script.txt`** →
   `scripts/make-cues.mjs` → timeline → bed musik → mix ber-ducking → MP4. Audio adalah jamnya;
   naskah yang berubah setelah audio dibuat memindahkan setiap tween.
   **Cek ejaan (wajib, kejadian nyata 2 Des):** ASR (whisper) sering salah
   mengeja kata bahasa Indonesia (`kayin`→kain, `lab`→lap, `bila selap`→bilas
   lap, `pisakan`→pisahkan, `lembab`→lembap, `putunjuk`→petunjuk,
   `dipake`→dipakai). Setelah `asr-words.py`, bandingkan SETIAP kata di
   `words.json` dengan token `script.txt`; perbaiki ejaan (`word`, `text`,
   `text_display`) TANPA mengubah timing, baru jalankan `make-cues.mjs`.
   Nol kata overlay boleh berbeda ejaan dari naskah. Tanpa kedua track,
   lewati langkah ini dan durasi tetap dari `DUR0`.
1. **Serap referensi & sumber brand.** Minta screenshot/potongan video
   referensi bila ada; petakan per shot (durasi, gerakan, jenis transisi,
   urutan atensi) — hanya RITMENYA, bukan kulitnya (Hukum #3). Warna, logo
   (path vektor ASLI, jangan digambar ulang), font, dan klaim fitur diambil
   dari sumber resmi PRODUK yang sedang dibuat — bukan dari referensi, bukan
   dari proyek lain, bukan karangan.
2. **Tulis rundown dari konsep yang dipilih** — tabel `detik | adegan |
   kalimat | visual`. Jumlah dan jenis adegan mengikuti konsep
   (`references/opener-konsep.md`), bukan pola hook → fitur → fitur → janji →
   logo → CTA. Total 25–40 detik. Minta persetujuan user atas rundown ini
   sebelum menulis kode; merombak rundown murah, merombak kode mahal.
3. **Scaffold arsitektur.** Opener/promo/bumper/typography: salin
   `assets/starter-opener.html` (stage 1920×1080, rig kamera `#world`, scene
   Three.js ber-state, helper timeline) lalu SEGERA ganti token warna, font,
   dan bahasa latarnya sesuai style brief — starter sengaja abu-abu. Explainer: salin starter sesuai gaya —
   `starter-explainer-kartun/-jurnalisme/-katalog/-sketsa.html` (mode
   kolase: kamera into/settle/look/home di atas cutout/foto, say/unsay per
   kata, draw anotasi, push-through antar adegan) atau
   `starter-explainer.html` (aksi kontinu: dunia mengalir, hero, objek
   dunia, view peta, whip). Semua sudah autoplay + loop tanpa player. Struktur multi-file dan
   penjelasan tiap keputusan ada di `references/architecture.md`.
4. **Bangun adegan satu per satu** dengan resep di
   `references/techniques.md` (split per huruf + motion blur berarah,
   pan 3D per kata, menu transisi, mockup UI). Kurva per peran,
   kontinuitas kecepatan, dan kontrak carrier transisi:
   `references/kurva-gerak.md`. Resep adalah perkakas, bukan
   daftar belanja: pakai hanya yang dituntut konsep.
5. **Verifikasi VISUAL, bukan cuma "kode jalan".** Kamu tidak bisa menonton
   video; kamu hanya bisa melihat FRAME. Potret 6–20 detik kunci (awal
   tiap adegan, saat teks muncul, transisi) dengan `scripts/snap.mjs`
   (puppeteer, buka `file://`, tanpa server), susun jadi lembar kontak, dan
   nilai seperti sutradara: teks kepotong? tumpang tindih? teks muncul
   sebelum kamera selesai? masih terasa slide? Perbaiki, potret lagi.
   JANGAN merender semua frame untuk mengecek — itu ribuan gambar dan bukan
   verifikasi; render penuh hanya untuk export MP4 (langkah 6) bila user
   memintanya. Tanpa Node: buka `?debug=1`, scrub manual, screenshot.
6. **Serahkan MP4, dan `index.html` sebagai sumbernya.** Yang ditonton adalah
   `output/<slug>.mp4` (30 fps, H.264 + AAC, < 20 MB): `scripts/
   export-frames.mjs` merender tiap frame ke PNG lalu ffmpeg
   menggabungkannya dan memux audio — bebas frame drop. `index.html` tetap
   satu berkas yang bisa diklik dua kali: CSS dan JS INLINE (module lokal
   `<script type="module" src="…">` diblokir CORS saat `file://`), library
   dari CDN, aset (ikon/gambar) relatif di folder yang sama, tanpa server/Node
   untuk DITONTON. Server no-cache (`scripts/serve.py`) hanya alat KERJA.
   Tanpa player di layar (lihat "Player"); sebutkan `?debug=1` untuk scrub.
   MP4 penuh bukan alat pengecekan — potret detik kunci dengan `snap.mjs`.

6c. **Mix VO + musik: jangan pakai label stream yang sama dua kali, dan
   buktikan VO ada sebelum menyerahkan.** Jebakan label `[vo]` ganda (VO hilang
   senyap dari mix) dan pola benarnya (`asplit=2`) ada di `references/techniques.md`
   §10 "Jebakan".

   Bukti wajib sebelum menyerahkan (dua-duanya, bukan salah satu):
   - Korelasi VO vs mix: prosedur pengukurannya ada di `references/voiceover.md`
     (cross-correlation 8 kHz mono terhadap `voiceover.wav`, puncak di `voDelay`,
     corr > 0,99).
   - ASR pada audio final TANPA `--script`. Skrip `asr-words.py` mengisi
     `text_display` dari naskah saat `--script` diberikan, sehingga "100%
     cocok" bisa berarti naskahnya hanya disalin, bukan diucapkan. Tanpa
     `--script`, `segments[].text` adalah hasil dengar sungguhan.
   - Musik bed jangan sampai hilang gara-gara ducking ekstrem: ukur RMS
     intro (sebelum VO) dan saat ucapan; selisih sehat ±5–7 dB.

6b. **Sebelum export: pastikan server menyajikan DIREKTORI PROYEK INI.** URL
   `http://127.0.0.1:<port>/index.html` bisa saja dilayani server proyek LAIN
   yang masih hidup dari sesi sebelumnya — exporter lalu memotret video orang
   lain, mux audio proyek ini, dan hasilnya tampak wajar sampai frame
   diperiksa. Cek wajib (satu perintah, dua bukti):

```bash
ss -tlnp | grep <port>            # pid pemilik port
readlink /proc/<pid>/cwd          # HARUS = folder proyek ini
```

   Kalau beda: matikan server itu, jalankan `python3 -m http.server <port>`
   dari folder proyek, lalu ulangi cek. Sesudah render, buktikan frame berasal
   dari proyek ini — bandingkan satu frame dengan video lain memakai MAE
   (`numpy.abs(a-b).mean()`, harus jauh di atas ~10) dan OCR teks besar;
   kecocokan MAE <5 berarti frame proyek lain. Jangan percaya laporan worker
   "render selesai" tanpa bukti ini.

6d. **Cek berkas jadi sebelum menulis publish.** Salin `qc/` dari skill ini
   ke proyek, lalu jalankan gate yang membaca tabel waktu, halaman, dan MP4 —
   bukan timeline:

```bash
python3 qc/cues_gate.py             # tabel waktu: urutan kata + ekor = CUES.dur
python3 qc/sync_gate.py             # kata muncul di detiknya, tidak sebelum (butuh kasus)
python3 qc/geometry_gate.py         # kotak aman, rail, garis baca, cap height, tabrakan
python3 qc/safe_band.py             # kotak aman 9:16 (atau: python3 qc/safe_band.py 16x9)
python3 qc/cek.py output/<slug>.mp4 # blackdetect + freezedetect + loudness
```

   `sync_gate.py` dan `geometry_gate.py` membaca halaman di headless browser
   (puppeteer/puppeteer-core + Chrome; `BITS_BROWSER=/path/chrome` bila perlu),
   `seek()` lewat `window.OPENER.seek` seperti `scripts/snap.mjs`. Kasus sync
   di `qc/sync-cases.json` — satu `{"text", "t_vo"}` per kata kunci yang
   digambar, `t_vo` dalam detik voiceover; kosong → gate menolak jalan
   (gate yang tidak memeriksa apa-apa bukan gate). Temuan bersifat nasihat:
   perbaiki adegannya, atau tulis alasannya di samping beat.

   `cek.py` gagal bila ada bingkai hitam ≥0,5 dtk, bingkai beku ≥1 dtk, atau
   campuran di luar [−17,−14] LUFS / true peak > −1 dBTP. Angka tiap temuan
   dicetak, jadi perbaikannya juga terukur: beku → tambah gerak nyata (grain
   mati di kuantisasi H.264), loudness → perbaiki audio saja
   (`-c:v copy -af volume=<dB> -c:a aac -b:a 192k`), jangan render ulang.
   Tanpa angka itu lolos, `publish.txt` belum boleh ditulis.

7. **Khusus explainer: naskah VO + ajakan merekam** — pesan penutup wajib
   memuat naskah VO lengkap dan meminta user merekam/generate lalu mengirim
   ulang audionya untuk disinkronkan. Detail bentuk naskah, petunjuk rekam,
   dan retime di `references/explainer.md` → "Penyerahan".

7b. **Tulis `output/publish.txt` — wajib, bukan pelengkap.** Kamu yang
   menulis captionnya; tidak ada generator, dan itu memang yang menghasilkan
   caption terbaik. Sebelum menulis:

   - **Ukur dulu berkasnya**, jangan mengarang header:

```bash
ffprobe -v error -show_entries \
  stream=codec_name,width,height,r_frame_rate,channels:format=duration,size \
  -of default=nw=1 output/<slug>.mp4
ffmpeg -hide_banner -i output/<slug>.mp4 \
  -af loudnorm=print_format=summary -f null - 2>&1 | \
  grep -E "Input Integrated|Input True Peak"
```

   - **Periksa setiap angka di caption terhadap `script.txt`.** Angka yang
     tidak pernah diucapkan video adalah klaim palsu menempel di wajah user —
     satu-satunya hal di sini yang benar-benar salah, bukan selera.
   - **Jangan menimpa `publish.txt` yang sudah ada** tanpa membacanya dulu;
     itu satu-satunya berkas yang mungkin diedit tangan.

   Panjang caption, jumlah tag, dan panjang hook mengikuti
   `references/publish.md` (template + angka) dan
   `bits-video-produksi: references/aturan-bersama.md`
   §5–6 (aturan normatif + alasan tiap angka) — itu syarat bentuk, bukan saran.

8. **Bersih-bersih hanya menyentuh yang TIDAK dipakai revisi.** Revisi hampir
   selalu datang setelah penyerahan, jadi default-nya: simpan. Buang hanya
   berkas yang (a) tidak dibaca ulang oleh revisi mana pun DAN (b) bisa
   direproduksi persis dengan satu perintah. Bila ragu, simpan dan sebutkan
   ukurannya di pesan penutup — user yang memutuskan, bukan kamu.

   | Kategori | Contoh | Tindakan |
   |---|---|---|
   | Hasil antara yang sudah digantikan | `audio/mix.wav` saat `mix-norm.wav` yang dipakai, `frames/` setelah MP4 jadi, folder aset kosong | buang, boleh tanpa bertanya |
   | Reproducible dengan satu perintah | `audio/music.wav` (`make_music.py`), `node_modules/` (`npm i`) | buang hanya bila user sudah bilang akan render ulang; kalau tidak, tanya dulu |
   | **Sumber yang tidak bisa dipulihkan murah** | `audio/voiceover.wav` (kuota TTS + intonasi berubah), `audio/words.json` + `audio/cues.js` (ASR ulang geser ±0,1 dtk → semua tween meleset), `script.txt` (sumber penyelarasan ejaan), `index.html`, MP4 final | **jangan pernah** |
   | Alat kerja & nilai | `scripts/*` salinan skill, skrip pengukur (`framechk`/`eyechk`/`rigchk`), frame bukti (`verify.png`), `README.md`, `vo-script.md` | simpan — ukurannya nol dan itulah yang dipakai merevisi |

   Yang boleh dibuang tanpa bertanya hanya kategori pertama. `work/` memang
   disposable (`references/voiceover.md` §3). Jangan menyapu folder dengan
   `rm -rf` pola luas — sebut berkasnya satu per satu di pesan penutup agar
   user tahu apa yang hilang dan berapa biaya render ulangnya.

## Checklist sebelum menyerahkan

- [ ] Style brief (tema, palet dari brand, font display berkarakter dari Google Fonts di `assets/fonts/`, satu
      bahasa latar, tanda tangan gerak, momen istimewa) ditulis dan disetujui
      SEBELUM kode
- [ ] Tidak ada sisa placeholder starter (abu-abu, font sistem, nebula bila
      arah gayanya lain) dan tidak ada kulit referensi yang disalin (palet,
      font, tekstur, tata letak, kalimat)
- [ ] Berbeda dari opener/promo sebelumnya: minimal tiga dari palet, font,
      bahasa latar, tanda tangan gerak
- [ ] Opener/promo: tiga kandidat konsep ditulis dan satu dipilih; sidik jari
      struktur tertulis dan berbeda dari opener sebelumnya; paling banyak dua
      komponen kanonik (teks zoom → keluar kiri, tiga tile, input diketik,
      push-through, light leak, logo + CTA di tengah), masing-masing dituntut
      konsep (`references/opener-konsep.md`); tidak menyalin contoh konsep
      (pembuka/penutup berbeda dari contohnya, ≤ 1 momen ✦ yang ditransformasi,
      palet dan bentuk dari brand user)
- [ ] App/SaaS: minimal satu babak UI hidup — dirakit, dipakai, menghasilkan —
      dari komponen produk user, bukan screenshot diam yang di-zoom
      (`references/opener-konsep.md` bagian animasi UI); bila demo terasa
      statis, klik penting diikuti kamera (dekat → klik → mundur/geser),
      tidak di setiap klik (`techniques.md` §8)
- [ ] Teks hidup (Hukum #4): sentence case bobot 500–600, penekanan jelas,
      tanpa titik otomatis (tanda baca hanya bila mengubah arti/irama),
      ukuran/arah/posisi bergantian antar adegan;
      kapital-tebal hanya di satu adegan. Sorotan kata hanya bila style brief
      memilihnya (bukan otomatis di setiap kalimat, bukan pill + bintang
      warisan proyek lain)
- [ ] Latar tunduk (Hukum #4): di bawah teks luminance ≤ 25 % atau ≥ 80 %,
      elemen latar redup dan berwarna gelap di kantong teks; uji grayscale —
      tidak ada latar seterang huruf
- [ ] Transisi dipilih pada batas yang membutuhkan; tidak otomatis semua
      batas diberi efek atau semua efek dihapus. Objek penyapu punya makna
      dalam adegan; kecepatan, amplitudo, dan jeda sudah diperiksa.
- [ ] Permukaan latar dari menu §7d: ≥ 2 lapis (dasar + cahaya/tekstur/
      blob), warna dari palet — tidak flat satu warna, bukan hitam/putih murni
- [ ] Gaya render objek satu keluarga (§7e), atau pergantiannya dijadikan momen
- [ ] Opener berfoto: sumber foto disepakati user (foto user / generate MCP /
      stok berlisensi), wajah fiktif bila di-generate, logo/teks brand ditambahkan
      di kode, foto dianimasikan (pop, parallax, wadah) — bukan Ken Burns saja
- [ ] Bila memakai grainy gradient/butiran: butiran masih terlihat di MP4 hasil encode
      dan gradien tidak banding
- [ ] Bila memakai video: klip dipasang lewat `clip()` (tanpa `autoplay`/`loop`), dibungkus
      elemen yang dianimasikan, sumbernya disepakati user, folder `assets/` disebutkan saat
      penyerahan, dan detik yang berisi klip sudah dipotret (`snap.mjs`)
- [ ] Gerak latar dipilih dari menu §7c dan BERBEDA dari proyek sebelumnya;
      tidak ada batang/garis melintas ke samping kecuali tema kecepatan/
      aliran dan belum dipakai di proyek sebelumnya
- [ ] Latar bergerak di setiap adegan (tidak ada latar diam); pergantian warna
      latar boleh kapan dibutuhkan asal punya pemicu terlihat
- [ ] Lolos 6 poin "Larangan struktural" (bukan section yang di-fade, ada
      benang merah visual, ≤ 2 tingkat teks, gerak tiap detik, transisi
      bervariasi, starter yang benar)
- [ ] Tanpa player di layar; autoplay; loop; `?debug=1` untuk scrub
- [ ] Opener: satu gagasan utama tanpa tumpukan badge; explainer: satu
      peristiwa dapat memuat beberapa beat dan objek yang saling berhubungan.
- [ ] Kamera, cut, dan gerak objek dipilih sesuai konteks; tidak ada keharusan
      menggerakkan kamera di tiap segmen. Saat kamera bergerak, seluruh dunia ikut.
- [ ] Tidak ada hold panjang yang mati: babak tanpa aksi objek yang besar mendapat
      perubahan ukuran shot ke elemen (wide ↔ medium close-up ↔ close-up) atau push pelan;
      napas kamera saja tidak dihitung. Label layar di luar rig, tidak terpotong zoom
- [ ] Teks di dalam objek berbingkai (label/tag/stiker/kartu/chip/badge) rata
      tengah MENDATAR DAN TEGAK, satu baris — diukur dari piksel bingkai jadi
      (titik tengah tinta vs bingkai ≤ 2 px, sisa atas/bawah sama), bukan dikira
- [ ] Motion blur berarah pada semua teks masuk/keluar
- [ ] Latar punya kedalaman (bukan satu warna
      flat), TIDAK lebih ramai daripada subjek; pergantian latar diputuskan
      per segmen di style brief dan, bila ada, terjadi di balik wipe/cut
- [ ] Glow dipakai pada objek (tile, bar, ikon dekor) — judul teks BERSIH
      (putih penuh + drop shadow tipis), kecuali user minta sebaliknya
- [ ] Font display ≠ font mockup UI; mockup memakai font produk aslinya
      (konsep klaim → cara → hasil: seluruh teks memakai font UI produk)
- [ ] Nol pemakaian `Date.now()` / `Math.random()` di jalur render
- [ ] MP4 ada di `output/<slug>.mp4`, 30 fps, dan **< 20 MB** (encode ulang
      `libx264 -crf 24 -preset slow -maxrate 2.3M -bufsize 4.6M -pix_fmt yuv420p
      -c:a copy -movflags +faststart` — encode ke berkas sementara lalu `mv`
      menimpa nama final; audio disalin utuh; `# CATATAN ENCODE` di publish.txt)
- [ ] `output/publish.txt` ada, header 7 baris, `# CHANNEL` satu kanal
- [ ] `qc/sync_gate.py` jalan dengan kasus terisi (`qc/sync-cases.json`,
      satu `{"text","t_vo"}` per kata kunci) — tidak ada kata muncul sebelum
      detiknya; `qc/geometry_gate.py` tanpa temuan LASTING (temuan bersifat
      nasihat: perbaiki, atau tulis alasannya)
- [ ] `qc/safe_band.py` lolos untuk rasio yang dipakai, dan `qc/cek.py` lolos
      pada MP4 jadi (nol bingkai hitam/beku, loudness di [−17,−14] LUFS,
      true peak ≤ −1 dBTP)
- [ ] Sudah dipotret di detik kunci (snap.mjs / ?debug=1) dan dilihat dengan
      mata; potret itu alat cek — MP4 penuh tetap wajib diserahkan
- [ ] Ada suara? Halaman menahan di frame awal bila autoplay diblokir dan mulai
      bersama suara pada gestur pertama — tidak pernah mulai tanpa suara; tanpa
      file peluncur (`.cmd`/`.bat`)
- [ ] Explainer kolase: kamera punya koreografi (close-up → meluncur → zoom
      out), bukan hanya elemen in/out — lihat explainer.md "Resep kamera
      kolase: close-up → meluncur → zoom out". Kartun panggung: tidak ada frame dengan zoom < 1,08; kamera hanya
      bergerak di dalam panggung; antar panggung cut atau geser 96/72 px
- [ ] Kartun panggung: sendi diputar lewat proxy transform manual (tidak ada
      `transformOrigin`/`rotation` GSAP pada sendi, tidak ada tween `x/y`
      pada grup ber-`translate`); tiap panggung ≥10 benda bergerak; nol
      caption; kepala raster punya varian kedip + ekspresi
- [ ] Build lewat bridge AE: CAM di-nol-kan sebelum parenting, semua layer dunia
      ber-parent ke CAM, layer dibuat belakang → depan, keyframe bagian tubuh
      dalam ruang induk, contact sheet tiap panggung + master sudah dilihat,
      pesan penutup memuat Ctrl+S + hapus comp uji + perintah aerender
      (`references/ae-bridge-higgsfield.md`)
- [ ] Explainer: pesan penutup memuat naskah VO lengkap + ajakan merekam /
      generate sendiri dan mengirim ulang audionya untuk disinkronkan;
      `vo-script.md` tersimpan di folder proyek
- [ ] Explainer: gaya, rasio, durasi, dan suara sudah ditanya dalam SATU
      pertanyaan (kecuali yang sudah disebut user) sebelum menulis kode;
      durasi mengikuti brief/VO; jumlah adegan mengikuti konteks, bukan durasi ÷ 6
- [ ] Rasio default **9:16 1080×1920**; 16:9 hanya bila user menyebutnya
      (YouTube/layar). Tanpa
      subtitle/caption kecuali diminta. Tata letak referensi (panel, subtitle)
      tidak disalin — hanya prinsipnya
- [ ] Explainer topik aksi/kecepatan: satu subjek hadir dari awal sampai
      akhir, latar terus mengalir, angka hidup di dalam dunia (subjek
      melintas di depannya) — lihat explainer.md "Gaya kelima: aksi kontinu"
- [ ] Sudut pandang berganti: tidak ada tiga adegan berturut-turut dengan
      sudut yang sama; tiap fakta dapat instrumennya (speedometer, peta,
      profil ketinggian, balapan peta, interior, tampak depan) — lihat
      explainer.md "Sudut pandang WAJIB berganti"; kamera bernapas
- [ ] Tidak ada teks di bawah 38 px pada panggung 1080 (body ≥ 44, label ≥ 38,
      kredit ≥ 38; ambang = 2,5% cap height dari sisi pendek — angka BITS, lihat
      `bits-video-produksi: references/aturan-bersama.md` §11) — ditonton di HP; teks hantu & anotasi bervariasi, bukan
      selalu outline / lingkaran putus-putus
- [ ] Kotak aman §11 dipatuhi: 4% dari tiap tepi, plus 13% atas / 20% bawah / 5%
      kiri-kanan untuk 9:16. `python3 qc/safe_band.py` membuktikan angkanya
- [ ] Explainer: tiap orang/perusahaan/tempat/produk yang DISEBUT tampil
      fotonya di adegan itu (lihat explainer.md → "Entitas yang disebut")
- [ ] `index.html` terbuka langsung lewat `file://` (klik dua kali) tanpa
      server — CSS/JS inline, tidak ada `src` module lokal
- [ ] Angka yang berubah tiap frame (jam, counter) memakai
      `font-variant-numeric:tabular-nums` + `min-width` supaya wadahnya
      tidak berubah lebar
- [ ] Ejaan `words.json`/`cues.js` = `script.txt` — nol kata hasil ASR salah eja; timing tak berubah
- [ ] Bersih-bersih mengikuti alur kerja #8: hanya kategori "hasil antara"
      yang dibuang tanpa bertanya; `voiceover.wav`, `words.json`, `cues.js`,
      `script.txt`, `index.html`, MP4, alat ukur, dan `verify.png` tetap ada;
      berkas yang dibuang disebut satu per satu di pesan penutup

## Pesan penyerahan

Bentuk pesannya aturan BITS, bukan aturan skill ini:
`bits-video-produksi: references/aturan-bersama.md` §12 — Bahasa Indonesia,
baris `Berkas`/`Durasi`/`Bingkai`/`Ukuran`/`Caption`, dan blok `Pemeriksaan`
berisi **angka terukur** (LUFS, true peak, nol bingkai hitam/beku). Baris yang
tidak berlaku dihapus, bukan diisi "n/a". Tanpa angka, penyerahan belum
diverifikasi.

Untuk build explainer, pesan penutup juga memuat naskah VO lengkap + ajakan
merekam (langkah 7), dan daftar berkas yang dibuang (langkah 8).

## Jebakan yang sudah memakan korban

Jebakan lengkap (termasuk yang memakan korban) ada di `references/techniques.md` §10 "Jebakan" — baca sebelum render.

Jebakan tambahan produksi 7 Des 2026 (motor-aki; cek KODE, bukan model/kunci):

1. **`API_KEY_INVALID`: rotasi bila keypool, BLOCK bila kunci tunggal.** Salinan `tts-gemini.py` proyek lama menghentikan loop saat `API_KEY_INVALID` (dianggap error non-kuota). Di keypool BITS sebagian kunci memang invalid (pernah mati mendadak 27 Nov), jadi tambahkan `"API_KEY_INVALID", "API key not valid"` ke daftar `quota_style` agar rotasi lanjut. Tapi bila hanya ada SATU kunci (`~/.hermes/.env`), rotasi tidak punya tujuan: `400 API_KEY_INVALID` = kunci di-disable server-side → **BLOCK dan lapor**, jangan fallback TTS lain. Uji `uji-kunci-tts.py` sebelum menyimpulkan TTS mati.
2. **Tween x/y absolut merusak grup SVG ber-attr translate.** `tl.fromTo(g,{y:-90},{y:0})` pada `<g transform="translate(540 1080)">` MENIMPA matriksnya (computed ty=0; objek lompat ke atas layar). Bentuk aman masuk/keluar: relatif `y:'-=90'` → `y:'+=90'`. Deteksi: bandingkan `getComputedStyle(g).transform` vs `getAttribute('transform')` via inspector puppeteer.
3. **SVG tanpa width/height ter-crop di layout potret.** Hanya `viewBox`: konten digambar seolah 1080x1080 — semua di bawah y>1080 hilang. Selalu tulis `width="1080" height="1920"` eksplisit.
4. **Elemen anak di anim[] butuh set opacity eksplisit.** Sub-grup yang ikut `anim.forEach(set opacity 0)` (barFill, jarum, klempen, lampu, fill) tetap opacity 0 walau adegan induknya `tl.set(scene,{opacity:1})`. Tiap anak butuh `tl.set(el,{opacity:1},t)` sendiri — atau keluarkan dari anim[]. Gejala: "adegan kosong padahal kodenya ada".
5. **Vision bukan bukti akhir untuk teks besar.** Model vision bisa salah baca teks besar walau pikselnya benar (terjadi: papan BENGKEL dilaporkan cuma "TERDEKAT" saat DOM bbox benar). Bukti akhir: skrip hitung piksel warna (tol ±45) di band koordinat teks — >1000 px berarti teks ada.
6. **Mix ducking: VO harus MASUK amix, bukan cuma jadi sidechain.** Graf [musik][vo]sidechaincompress lalu amix(musik penuh, musik ducked) membuat VO tidak pernah terdengar — "puncak korelasi" tetap muncul dari jalur sidechain, ASR 0 persen. Pola benar: asplit=2 pada VO (satu cabang -> amix, satu cabang -> sidechain), musik hanya main input kompresor: `[1:a]adelay...,asplit=2[vo][vsc]; [mus][vsc]sidechaincompress[mduck]; [vo][mduck]amix`. Gejala pendamping: ASR per jendela menghasilkan teks SAMA persis di semua jendela (mis. "Terima kasih kerana menonton") = halusinasi whisper pada audio musik-doang; bukti VO hidup hanya dari ASR MP4 final. Kalibrasi alat: VO vs VO shift 1 dtk dengan korelasi penuh sudah dekat nol (ucapan terdekorasi) — jangan simpulkan VO hilang dari angka korelasi kasar, buktikan lewat ASR jendela + puncak pada lag yang diharapkan.
7. **Teks di dalam rig kamera terpotong saat zoom > 1,2.** Baris `.line`/`.tag` yang berada di `#world` ikut terskala; pada s 1,42 lebar teks 1272 px keluar frame (tinta menyentuh x=0). Solusi: pindahkan `<div id="dom">` keluar dari `#world` ke level `#stage` (sebelum grain/vignette); teks tidak pernah terpotong zoom dan posisinya stabil di ruang layar. Kamera WAJIB diklem agar tepi dunia tidak terlihat: `sc = max(s, W/(2fx), H/(2fy), H/(2(H-fy)), W/(2(W-fx)))` — tanpa clamp, fy>960 memperlihatkan strip gelap tepi dunia di wide. Cek koreksi: pemanggil `insertBefore(..., $('#dom'))` (seeding gelembung) harus ikut diubah bila dom pindah keluar world, kalau tidak halaman error saat load.

## After Effects — langsung lewat bridge Higgsfield

Bila After Effects sudah terbuka, MCP bridge `ae_*` Higgsfield tersambung, dan user
meminta animasi/explainer dibangun di AE, bangun langsung lewat perintah bridge. Baca
`references/ae-bridge-higgsfield.md`: kerangka comp lewat satu Lottie kecil, null
`CAM` per panggung (anchor & position di-nol-kan SEBELUM parenting), ilustrasi
dari SVG-kode → PNG 2× (`scripts/ae/bridge/aset-svg.py` + `svg2png.cjs`), karakter
sebagai shape asli AE bersendi (`scripts/ae/bridge/rig-tokoh.py`, ±90 op per tokoh),
keyframe bagian tubuh dalam ruang induk, verifikasi lewat contact sheet (relay
bila r2.dev diblokir). Hukum kartun panggung tetap berlaku penuh. Bridge tidak
bisa menyimpan/merender dan tidak bisa menyusun ulang urutan layer — sebutkan itu
dan buat layer dari belakang ke depan. Build 10 panggung ≈ 1 jam, 0 kredit.

## Isi paket

| Berkas | Kapan dibaca |
|---|---|
| `references/kartun-panggung.md` | KARTUN PANGGUNG: satu panggung per adegan, kamera ≥1,08, cut/geser 96 px, rig sendi + transform manual, kepala raster + ekspresi lokal, nol caption, palet flat |
| `assets/starter-explainer-panggung.html` | EXPLAINER kartun panggung: sistem panggung + kamera per panggung, `J()` sendi, `character()` (kepala vektor atau raster), whoosh 96 px, contoh dua panggung |
| `scripts/kepala-ekspresi.py` | kepala hasil generate → varian senang/cemas/kaget + kedip, dibuat lokal (deteksi pupil & mulut) |
| `scripts/chip-centring.py` | verifikasi tengah-dua-arah teks di chip/badge dari piksel bingkai jadi (auto deteksi warna dasar, keluar kode 1 bila meleset) |
| `references/ae-bridge-higgsfield.md` | BRIDGE: membangun kartun panggung langsung di AE lewat MCP Higgsfield — batas bridge, jebakan (null 960,540; parent ke CAM berkeyframe; reorder rusak), arsitektur CAM per panggung, rig native, relay contact sheet, penyerahan |
| `scripts/ae/bridge/aset-svg.py`, `svg2png.cjs`, `rig-tokoh.py` | BRIDGE: aset ilustrasi dari kode → SVG + manifest → PNG 2× (puppeteer); generator ±90 op `ae_batch` untuk satu karakter bersendi |
| `references/anti-ppt.md` | sebelum mendesain adegan |
| `references/type-presets.md` | delapan register tipografi (display + meta + accent + capRatio) — titik awal, bukan katalog terkunci; keluarga dipilih langsung di kode, jadi tidak ada variabel preset dan tidak ada gate (`bits-video-produksi: references/aturan-bersama.md` §8) |
| `references/opener-konsep.md` | OPENER/PROMO sebelum rundown: tiga kandidat konsep, menu 19 konsep (termasuk estafet benda, pamer sistem brand, klaim → cara → hasil, ekosistem UI hidup, pop flat berfoto, menembus bentuk bergradien, dan tur produk berselang klaim, semuanya diturunkan dari layanan/aset/produk brand), panduan layout-warna-ritme, panduan animasi UI untuk app/SaaS, panduan foto dalam opener (input user / generate via MCP), menu fitur, pembuka, penutup, transisi tanpa cut yang dibawa objek, sidik jari struktur — mencegah kerangka template |
| `references/explainer.md` | bila yang diminta explainer/video penjelasan (kartun+VO, jurnalisme visual foto, katalog putih, sketsa vintage, aksi kontinu, atau kartun panggung = gaya 6; default 9:16, 16:9 hanya bila user menyebutnya) |
| `references/architecture.md` | saat scaffold / butuh alasan di balik struktur |
| `references/techniques.md` | saat membangun adegan & efek (termasuk ukuran shot §3b, grainy gradient §7d, menu gaya render objek §7e, dan video sebagai layer footage §9b) |
| `references/kurva-gerak.md` | CRAFT: kurva per peran, kontinuitas kecepatan, kontrak carrier transisi, bendera review (POP/STUTTER/HITCH/…) — baca sebelum timeline & saat transisi terasa salah |
| `references/roadmap.md` | saat mengembangkan skill ini lebih lanjut |
| `assets/starter-opener.html` | titik awal OPENER/promo — arsitektur + perkakas (8 pintu teks, transisi opsional); SENGAJA tanpa urutan adegan contoh, kerangka dari `opener-konsep.md` |
| `assets/starter-explainer.html` | EXPLAINER gaya aksi kontinu (vektor): mode aliran (strip + hero + objek dunia) + view peta + whip + contoh mode kolase |
| `assets/starter-explainer-kartun.html` | EXPLAINER kartun kolase: kertas krem + grain + noda, cutout ilustrasi, Bricolage + Caveat, pill warna |
| `assets/starter-explainer-jurnalisme.html` | EXPLAINER jurnalisme visual: hitam + grain, foto asli + tag sumber, Barlow Condensed + Plex Mono, highlighter kuning/merah, anotasi putus |
| `assets/starter-explainer-katalog.html` | EXPLAINER katalog putih: grid samar, cutout foto, Archivo Black + Caveat + Inter, highlighter kuning |
| `assets/starter-explainer-sketsa.html` | EXPLAINER sketsa vintage: kertas sepia (tekstur CSS), cutout ukiran multiply, Playfair + Garamond + Cinzel, karat & emas |
| `scripts/serve.py` | dev server no-cache (opsional, butuh Python; hanya bila memakai module lokal) |
| `scripts/snap.mjs` | VERIFIKASI: potret detik kunci → lembar kontak (opsional, butuh Node + puppeteer) |
| `scripts/vo-pauses.html` | deteksi jeda VO di browser (pengganti ffmpeg silencedetect, tanpa instal) |
| `scripts/export-frames.mjs` | EXPORT: render semua frame → MP4, hanya bila diminta (opsional, butuh Node + puppeteer + ffmpeg) |
| `references/voiceover.md` | ALUR VO: naskah → Gemini TTS → word timing → `audio/cues.js` → `saySync` → MP4 ber-audio; termasuk `?ratio=9x16` dan kewajiban ukur loudness |
| `scripts/tts-gemini.py` | TTS: `script.txt` → `audio/voiceover.wav` (payload, fallback model, kuota, cek durasi) |
| `scripts/asr-words.py` | ASR: `audio/voiceover.wav` → `audio/words.json` per kata, `text_display` diselaraskan ke `script.txt` |
| `scripts/make-cues.mjs` | `audio/words.json` → `audio/cues.js` (dimuat lewat `<script>`, jadi tetap jalan di `file://`) |
| `scripts/make_music.py` | MUSIK: bed sintetis generatif. **Wajib `--brief`** — teks bebas tentang suasana topik; brief menentukan skala, progresi akor, keluarga timbre (kapur/kayu/kaca/logam), gerak bass, kerapatan arp, tekstur, tempo, dan benih acak. Opsional `--tempo`, `--seed`. 48 kHz stereo, hanya butuh numpy |
| `references/imagegen.md` | GAMBAR: rantai model berurutan (`phoenix → flux2dev → lucid → schnell → pollinations`), ukuran yang dipatuhi, larangan generate wajah nyata |
| `scripts/image-gen.py` | GAMBAR: `--prompt`/`--out`/`--size`/`--model`, selalu PNG, mencatat model & percobaan ke `work/image-meta.json` |
| `references/publish.md` | PUBLISH: bentuk `output/publish.txt`, perintah `ffprobe`/`loudnorm` untuk header, petunjuk caption per platform, larangan skeleton |
| `qc/cues_gate.py` | SINKRON: `audio/cues.js` — urutan waktu kata, tidak ada tumpang tindih, ekor = `CUES.dur` |
| `qc/sync_gate.py` | SINKRON RENDERED: halaman di headless browser, `OPENER.seek` — kata kunci terlihat di `t_vo + vo_delay + 0,10` dan tidak terlihat di `−0,15`; kasus dari `qc/sync-cases.json` (kosong → menolak); `--report` untuk cetak tanpa gagal |
| `qc/geometry_gate.py` | GEOMETRI RENDERED: halaman di headless browser — 4% tepi, kotak potret 13/20/5, rail 55/88, garis baca 28%, cap height per-face terukur, tabrakan cover >2%; `--samples N`, `--deco`, `--report` |
| `qc/safe_band.py` | GEOMETRI: kotak aman 9:16 / 16:9 dari GUIDE §2 — gagal bila angka kotak melenceng |
| `qc/cek.py` | QC BERKAS JADI: `blackdetect` + `freezedetect` + loudness/true peak dari MP4, angka tiap temuan dicetak |
