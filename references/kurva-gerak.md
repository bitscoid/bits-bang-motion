# Kurva gerak — peran, kontinuitas kecepatan, kontrak carrier, dan bendera review

Baca ini sebelum menulis kode timeline, dan baca lagi saat sebuah transisi
terasa salah.

Sumber yang sama dengan `CRAFT.md` di skill Remotion/HyperFrames:
`Tarquished/motioner` (MIT, © 2026 Motioner contributors), ditulis untuk
60 fps dan edit berbasis musik. Workflow ini berjalan di **30 fps** dan
dipimpin **voiceover**, jadi angka frame dibagi dua dan tiap referensi beat
adalah kata yang diucapkan dari `audio/cues.js` — bukan detik musik. Beda
mesin dengan versi lain: di sini kurva hidup di GSAP
(`power4.out`, `back.out(1.4)`, `expo.out`), satu timeline `paused` yang
di-`seek`, dan tiap adegan satu dunia yang dikamera — bukan slide yang
menyala-mati.

## 1. Kurva per peran

Pilih kurva dari **apa gerakannya**, bukan dari rasa sesaat.

| Peran | GSAP | Catatan |
|---|---|---|
| Sesuatu datang; dunia merespons | `power4.out`, 0,3–0,5 dtk | mulai cepat, mendarat panjang — default masuk |
| Objek berpindah A→B; gerak kamera | `power2.inOut` atau `sine.inOut` | simetris, tanpa patahan kecepatan |
| Carrier morph / elemen bersama | `power3.inOut` | tengah mantap, mendarat lembut |
| Reveal tumbuh dari sebuah elemen | `power3.out` dari posisi elemen itu | meninggalkan pelan, mengisi cepat |
| Whip / push-through | `power3.in` keluar, `power4.out` masuk | tengah ganas, dipotong di puncak |
| Keluar frame | `power2.in`, 0,12–0,18 dtk | hanya bila benar-benar pergi |
| Wind-up sebelum gerak besar | gerak kecil berlawanan dulu | 5–10% jarak |
| Umpan balik taktil | `back.out(1.4–3)` | overshoot hanya untuk benda yang "terhantam" |
| Element masuk dari bawah (cutout) | `back.out(1.4)` + drop-shadow | kartun panggung, kolase |

Tidak pernah `linear` untuk gerak yang terlihat, kecuali drift konstan dan
putaran loop. Tidak pernah scale dari 0 untuk elemen UI-like: mulai 0,6–0,85
dengan opacity 0.

## 2. Kontinuitas kecepatan — penyebab "patah-patah"

Mata melihat akselerasi, bukan posisi. Di 30 fps patahan kecepatan **dua
kali lebih terlihat** daripada di 60: tiap frame melangkah lebih jauh, jadi
patahannya mendarat di frame yang disadari penonton.

- **Melewati sebuah key:** jangan merangkai dua tween yang masing-masing
  ease ke nol di key itu. Satu gerak satu tween melalui key-nya; jeda nyata
  diberi tanda eksplisit (`tl.to({}, {duration: x})`).
- **Satu kurva per gestur.** Jangan menyambung bagian cepat dan bagian lambat.
- **Mulai dari diam.** Periksa kurva dengan menghitung jarak per frame untuk
  panjang gerak yang sebenarnya, bukan dengan mata: gerak 700 px, 15 frame
  pada `power4.out` berjalan kira-kira 3, 9, 17, 28, 40 px per frame — kurva
  yang curam berjalan 16, 64, 140 px per frame dan terbaca teleport.
- **Gerak idle berakhir dengan kecepatan nol di titik serah.** Bob yang
  ditulis `sin` berada pada kecepatan penuh saat melintas nol — bentuk dengan
  `sin²`, atau redam amplitudonya sebelum gerak lain mengambil alih elemen.
- **Kamera bernapas tidak boleh menyentak**: drift `sine.inOut` berantai
  tanpa lompatan (`references/techniques.md` §4b); rantai yang melompat
  menghasilkan HITCH di tiap sambungan.
- **Denyut butuh attack.** Elemen yang melompat ke tinggi penuh dalam satu
  frame terbaca glitch: naik 2 frame, turun 8–12.

## 3. Waktu pada 30 fps

Dibagi dua dari sumber 60 fps; titik awal, lalu nilainya dari contact sheet.

| Aksi | Frame |
|---|---|
| Pop chip / badge | 5–8 |
| Masuk kartu / panel | 9–14 |
| Morph elemen bersama besar | 15–20 |
| Flood / reveal layar penuh | 20–25 |
| Push kamera halus | 30–75 |
| Stagger antar saudara | 2–4 |
| Tahan agar terbaca satu baris | 24 + 8 per kata (0,8 s + 0,25 s/kata) |
| Masuk teks per kata (`saySync`) | 0,3–0,45 dtk per kata, `power4.out` |

Cut tajam dan pendaratan morph diletakkan **di kata yang diucapkan**, bukan
di beat musik: narasi yang memimpin. Waktu katanya dari `audio/cues.js`
(`window.CUES.voDelay` + `seg.words[i].t`), bukan dari musik dan bukan dari
hitungan detik. Aturan saySync: `references/voiceover.md` §5.

## 4. Kontrak carrier (transisi antar adegan)

Tiap morph punya **sumber** (digambar adegan lama), **carrier** (digambar
hanya selama morph) dan **target** (digambar adegan baru):

```
t   <  mulai         sumber saja
mulai <= t < akhir   carrier saja   (frame pertama = piksel sumber, terakhir = piksel target)
t   >= akhir         target saja
```

Di mesin GSAP carrier biasanya satu elemen DOM yang di-tween menyeberang
adegan; kontraknya tetap sama, dan tiap butir di bawah lahir dari kegagalan
nyata:

1. **Hitung rect sumber dari fungsi yang menggambar sumber**, pada `mulai` —
   termasuk wobble idle, kamera, dan anticipasi. Carrier yang berangkat dari
   posisi "desain" melompat di frame pertamanya.
2. **Target identik piksel dengan frame terakhir carrier**: rect, radius,
   fill, shadow, ukuran konten. Definisikan keduanya dari satu konstanta
   bersama, bukan dengan mata.
3. **Satu carrier per elemen yang berpindah.** Kartu menjadi layar sementara
   judul dan barisnya ikut: carrier untuk wadah *dan* satu per anak — konten
   yang dibawa wadah harus mengecualikan mereka, atau judul tergambar dua
   kali.
4. **Stagger dengan delay di dalam jendela**, bukan dengan menggeser `start`.
   `start` yang bergeser menyisakan elemen tak digambar siapa pun satu-dua
   frame.
5. **Konten berganti berurutan**: konten lama selesai sebelum konten baru
   mulai.
6. **Geometri, bukan skala.** Animasikan rect/radius/posisi. `scale`
   mendistorsi sudut, border, shadow, dan melembutkan teks.
7. **Satu kurva untuk seluruh grup**, supaya serah terima terbaca satu
   gerakan.
8. **Sisa adegan baru datang di sekitar atau setelah carrier**, stagger ke
   luar. Jangan sudah duduk di belakangnya.
9. **Hanya carrier bergerak kecepatan penuh.** Yang lain sudah pergi atau
   sudah konvergen.
10. **Konten yang dibawa tetap hidup.** Render dengan frame *kini*, bukan
    `mulai` — snapshot beku berhenti bergerak selama morph lalu teleport di
    frame terakhir.
11. **Cocokkan semua properti di dua frame serah**: rect, radius, fill,
    border, shadow, glow, dekorasi, dan gerak.
12. **Yang di luar carrier keluar dengan animasi**, fade 4–6 frame di
    sekitar `mulai`. Tidak pernah menghilang di frame serah.

Menu transisi antar adegan (push-through, kartu berputar, object wipe
berkedalaman, dan larangan balok datar): `references/techniques.md` §4b–4c.

## 5. Memilih resep

Pilih dari apa yang di-share dua adegan, dan variasikan resep antar bagian
film.

| Dua adegan share… | Resep |
|---|---|
| wadah yang membesar/mengecil/berpindah | shared-element morph (satu carrier + satu per anak) |
| banyak objek kecil menjadi satu | converge: satelit terbang melengkung di bawah carrier hero |
| elemen berwarna yang bisa menjadi latar berikutnya | flood / iris dari elemen itu, warna sama |
| dua bentuk berbeda | path morph |
| kata dan kata dengan potongan sama | letter morph, mode travel |
| dua baris tanpa kemiripan | text roll — keluar, lalu masuk |
| titik menarik di dalam adegan | zoom-through sampai fill-nya jadi adegan berikut |
| dunia kontinu | whip-pan sepanjang satu strip dengan blur berarah |
| sebuah aksi (tap, jatuh, burst) | action-driven reveal |
| tidak ada | **cut di kata yang diucapkan**, dengan suara — lebih baik daripada morph palsu |

Jendela default 30 fps: container morph 15–20 frame, converge 18–24, flood
20–25, path morph 15–20, letter roll 18–23, whip 7–9, zoom-through 10–15.

## 6. Bendera review

Render draf, susun contact sheet (`scripts/snap.mjs` + tile), dan cari ini.
Nama-namanya dipakai bersama empat skill BITS; deteksinya di sini manual,
dari frame berurutan — plus dua detektor yang sudah jadi.

| Bendera | Arti | Penyebab lazim |
|---|---|---|
| **POP** | satu frame berubah jauh lebih besar dari tetangganya | snap, tukar lapisan yang tidak cocok, off-by-one `immediateRender`, kurva tersambung |
| **STUTTER** | satu frame berulang sementara tetangganya bergerak | hold di tengah gerak, posisi dibulatkan, klip video yang frame-rate-nya beda |
| **HITCH** | kecepatan runtuh 1–2 frame lalu lanjut | ease berantai yang melintasi key |
| **FLASH** | kecerahan melonjak lalu kembali | frame putih/hitam tak sengaja, lapisan hilang satu frame |
| **BLANK** | frame nyaris seragam | tak ada di layar: jeda antar dua adegan |
| **COLORJUMP** | warna rata-rata melompat dalam satu frame | pergantian hue tanpa motivasi |
| **GHOST** | satu wilayah kehilangan detail sambil nyaris diam | double exposure, crossfade, teks hantu |
| **MUDDY** | kontras merosot di tengah jendela, di bawah kedua ujungnya | warna carrier dekat latar |
| **SOFT** | frame setelahnya lebih buram daripada sebelumnya | raster di-upscale, blur tersisa |
| **HANDOFF-JUMP** | wilayah kecil melompat di frame pertama/terakhir morph | konten carrier beku, shadow berbeda, elemen menghilang |
| **TELEPORT** | wilayah kecil berubah dalam satu frame | objek melompat; pop huruf yang sah juga bentuk ini — zoom dan putuskan |
| **JERK** | wilayah diam menjadi kecepatan penuh dalam satu frame | gerak tanpa ease-in pada sesuatu yang sudah terlihat |

Wajar, bukan cacat: COLORJUMP di frame tengah flood yang memang direncanakan;
satu POP di serah push-through yang warnanya sudah cocok; BLANK di frame
pertama film yang membuka sebelum subjeknya muncul.

Detektor yang tersedia: `qc/cek.py output/<slug>.mp4` menangkap
FLASH/BLANK (`blackdetect`) dan STUTTER (`freezedetect`) dari berkas jadi;
`qc/sync_gate.py` memastikan teks muncul di detiknya (salah satu bentuk
TELEPORT paling sering); crop zoom untuk serah terima curiga diambil dengan
`scripts/snap.mjs shots <t>` di sekitar objeknya. **COLORJUMP, GHOST,
MUDDY, SOFT, HANDOFF-JUMP** butuh strip frame berurutan di tiap cut — lihat
dengan mata, dan tulis di pesan penyerahan mana yang kamu periksa dan mana
yang tidak; gate yang diam-diam melaporkan "bersih" tanpa melihat lebih
buruk daripada tanpa gate.

## 7. Di mana ini menempati alur kerja

- Langkah timeline (rancangan waktu): putuskan serah terima dan jendelanya di
  sini; morph adalah keputusan timeline, bukan detail adegan.
- Langkah build: kontrak carrier mengatur kode adegan.
- Langkah QC: bendera bersifat nasihat. Baca, tulis vonis per batas adegan
  (`nama (frame): GOOD/WEAK/BROKEN — apa yang terlihat, sebab, perbaikan`),
  dan perbaiki yang BROKEN.

Tidak ada di sini yang mengesampingkan syarat keras di langkah 6d `SKILL.md`
(loudness, kontiguitas frame, kotak aman).
