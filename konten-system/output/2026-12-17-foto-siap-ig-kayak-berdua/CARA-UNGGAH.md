# Foto siap unggah Instagram — dua tamu berkayak menjelang senja (4 foto, unggahan pemilik 17 Des 2026; tanpa data jam EXIF)

Semua foto: lebar 1080 px (Full HD Instagram), tajam, warna sRGB, JPEG kualitas 95.

| Folder | Ukuran | Pakai untuk |
|---|---|---|
| `feed/` | 1080×1350 (4:5) | Feed. Paling besar di layar. Cocok untuk foto **tegak** (keempat foto ini tegak). |
| `asli/` | lebar 1080, rasio asli (3:4) | Feed tanpa dipotong sama sekali. |
| `story/` | 1080×1920 (9:16) | Story/Reels. |

Foto yang ada:
- `tanpajam-kayak-berdua-dari-belakang`: dua orang mendayung menjauh, dilihat dari belakang.
- `tanpajam-kayak-siluet-senja`: siluet kayak di laut jingga.
- `tanpajam-kayak-kecil-bingkai-daun`: kayak kecil di kejauhan, dibingkai daun.
- `tanpajam-kayak-siluet-dekat-dayung`: siluet dekat dari belakang, dayung terangkat.

**Tidak dibuat dan tidak di-commit** (wajah jelas, belum ada di `data/izin.md`; disimpan lokal saja, daftar di `mentah/2026-12-kayak-berdua/lewati-ig.txt`):
foto kayak didorong ke laut, pose hati, dan tangan terangkat. Bisa dipakai setelah izin tercatat di `data/izin.md`.

Dalam satu carousel, gunakan ukuran yang sama untuk semua foto (semua `feed/` atau semua `asli/`), karena Instagram memotong semua slide mengikuti foto pertama.

## Agar tidak pecah saat diunggah
1. Di Instagram: **Pengaturan dan aktivitas → Penggunaan data dan kualitas media → aktifkan "Unggah dengan kualitas tertinggi"**.
2. Pindahkan foto ke HP lewat Google Drive, atau kirim lewat WhatsApp sebagai **Dokumen** (bukan Galeri/Foto) agar tidak dikompres.
3. Jangan edit, crop, atau pakai filter lagi di aplikasi Instagram. Foto sudah berukuran pas, dan setiap crop membuat Instagram memperkecil ulang.
4. Unggah saat sinyal bagus (Wi-Fi). Dengan sinyal lemah, Instagram menurunkan kualitas.

Buat ulang: `python3 scripts/siap_ig.py mentah/2026-12-kayak-berdua output/2026-12-17-foto-siap-ig-kayak-berdua --lewati mentah/2026-12-kayak-berdua/lewati-ig.txt`
