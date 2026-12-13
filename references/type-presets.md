# Type presets — delapan register, bukan katalog terkunci

Delapan titik awal untuk memilih tipografi dari **topik**, bukan dari kebiasaan.
Tidak ada font yang terpasang di mesin: setiap keluarga diunduh dari Google Fonts
ke `assets/fonts/` proyek (atau dimuat dari CDN untuk build satu-berkas) dan
dirujuk dari sana. Tabel ini menyebut keluarga yang sudah terbukti; memakai
keluarga lain yang lebih cocok dengan topik **selalu sah** — sebutkan alasannya
di satu kalimat.

Tidak ada daftar font terlarang. Yang dilarang hanya mempertahankan default
karena itu jalur termurah: scaffold yang mengirim satu pasangan menghasilkan
pasangan itu di semua topik.

## Cara memakai

1. Baca register topiknya lebih dulu (berita? sejarah? angka? sistem?).
2. Pilih satu baris, lalu ambil tiga peran: **display** (judul/angka), **meta**
   (label, satuan, kredit), **accent** (tulisan tangan/sorotan) — accent opsional.
3. Periksa `capRatio` sebelum mengunci ukuran: `size = target_cap_px / capRatio`.
   Ambang cap height dan skala px panggung 1080 ada di
   `references/explainer.md` → ukuran teks minimum.
4. Sebutkan preset + alasannya di pesan penyerahan. Satu video satu register.

## Delapan register

| Preset | Cocok untuk | Display | Meta | Accent | capRatio (D / M / A) |
|---|---|---|---|---|---|
| `playful-rounded` | topik ringan: makanan, kebiasaan, anak, sains sehari-hari | Fredoka 600 | JetBrains Mono 500 | Caveat 700 | 0,71 / 0,73 / 0,66 |
| `playful-bold` | energik tapi hangat: fitness, produktivitas, how-to | Baloo Two 700 | Nunito 700 | Patrick Hand 400 | 0,69 / 0,71 / 0,68 |
| `poster-display` | budaya, musik, opini — judul adalah desainnya | Shrikhand 400 | Poppins 600 | Caveat 700 | 0,70 / 0,70 / 0,66 |
| `editorial` | esai, sejarah, analisis — suaranya tertulis | Fraunces 700 | JetBrains Mono 500 | Caveat 700 | 0,70 / 0,73 / 0,66 |
| `archival` | finansial, hukum, dokumen, arsip | Libre Caslon Text 700 | Space Mono 700 | Kalam 700 | 0,68 / 0,71 / 0,68 |
| `kinetic-impact` | statistik, rekor, hook, olahraga — angkanya argumen | Anton 400 | JetBrains Mono 500 | Caveat 700 | 0,73 / 0,73 / 0,66 |
| `technical` | sistem, kode, data, infrastruktur | Space Grotesk 700 | IBM Plex Mono 500 | Kalam 700 | 0,72 / 0,72 / 0,68 |
| `handwritten` | orang pertama, diary, reflektif | Caveat 700 | Nunito 600 | Indie Flower 400 | 0,66 / 0,71 / 0,68 |

## Batas kebebasan

Yang tidak boleh dilanggar bukan nama keluarganya, melainkan tiga hal:

- **Font display ≠ font mockup UI.** Mockup memakai font produk aslinya.
- **Tiga peran tidak dipegang satu keluarga** kecuali memang dirancang begitu
  (satu grotesk dengan tiga bobot) — keputusan yang disebutkan, bukan kelalaian.
- **Font asli lewat kode**, tidak pernah teks yang digambar oleh image generator.
