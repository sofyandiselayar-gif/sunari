# Foto siap unggah Instagram — sleeper bus (1 foto, unggahan pemilik 14 Des 2026)

Semua foto: lebar 1080 px (Full HD Instagram), tajam, warna sRGB, JPEG kualitas 95.

| Folder | Ukuran | Pakai untuk |
|---|---|---|
| `feed/` | 1080×1350 (4:5) | Feed. Paling besar di layar. Cocok untuk foto **tegak**. |
| `asli/` | lebar 1080, rasio asli | Feed untuk foto **mendatar** (tidak dipotong, objek tidak terpinggirkan). |
| `story/` | 1080×1920 (9:16) | Story/Reels. Foto mendatar dipasang utuh di atas latar buram. |

Dalam satu carousel, gunakan ukuran yang sama untuk semua foto (semua `feed/` atau semua `asli/` yang rasionya sama), karena Instagram memotong semua slide mengikuti foto pertama.

## Agar tidak pecah saat diunggah
1. Di Instagram: **Pengaturan dan aktivitas → Penggunaan data dan kualitas media → aktifkan "Unggah dengan kualitas tertinggi"**.
2. Pindahkan foto ke HP lewat Google Drive, atau kirim lewat WhatsApp sebagai **Dokumen** (bukan Galeri/Foto) agar tidak dikompres.
3. Jangan edit, crop, atau pakai filter lagi di aplikasi Instagram. Foto sudah berukuran pas, dan setiap crop membuat Instagram memperkecil ulang.
4. Unggah saat sinyal bagus (Wi-Fi). Dengan sinyal lemah, Instagram menurunkan kualitas.

Buat ulang: `python3 scripts/siap_ig.py mentah/2026-12-transportasi output/2026-12-14-foto-siap-ig-sleeper-bus`
