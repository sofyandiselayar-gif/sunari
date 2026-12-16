# SunaRi Beach Resort Selayar: aturan kerja repo

Repo ini berisi aset brand, konten media sosial, OTA, Google Business Profile, e-book, dan dokumen layanan SunaRi.
Lihat `README.md` untuk peta folder.

## Fakta
- Sumber fakta resmi: `konten-system/data/fakta.md`. Deskripsi kamar & fasilitas: `ota/DESKRIPSI_OTA_GOOGLE.md`.
- Tulis hanya fasilitas yang sudah dikonfirmasi. Yang belum pasti: tanyakan dulu, jangan ditebak dari foto.
- Harga kamar tidak dicantumkan di konten publik.

## Koreksi dari pemilik (wajib diikuti di semua file baru dan lama)
- 2026-12-15: **Tidak ada "lantai batu alam" di SunaRi.** Jangan tulis "lantai batu alam", "berlantai batu alam",
  "natural stone floor", atau label sejenis, walaupun foto kamar mandi tampak berbatu. Tulis "kamar mandi bernuansa bambu".
  Setiap koreksi baru: catat di sini dan di bagian "Koreksi dari pemilik" pada `konten-system/data/fakta.md`.

## Google Business Profile (`gbp/`)
- Teks posting Google tanpa nomor telepon, tautan, atau harga; pakai tombol.
- Desain seri kamar: foto berlabel + panah (`gbp/desain/standard.py [standard|vip-standard]`), palet SunaRi (label Driftwood Deep #5A3E31, teks Shell Cream #FBF4EC).
- Label dan teks dua bahasa: Indonesia di atas, Inggris di bawah.

## Ukuran foto per platform
- Google Business Profile: JPG/PNG 10 KB–5 MB, rekomendasi ≥720×720 px (min. 250×250). Posting 1200×900 (4:3), tab Foto 1200×1200 (1:1).
- Booking.com: lanskap saja, min. 2048×1080 px (ideal 4000×3000), maks. 19 MB. **Tanpa label, panah, logo, atau watermark**
  (Booking.com menolak/menurunkan foto berilustrasi). Jangan membesarkan foto untuk mengejar resolusi.
  Atas permintaan pemilik, tiap seri kamar juga punya versi coba `booking-label/` (berlabel, tanpa logo dan nomor WA); versi bersih `booking/` tetap yang utama.
- Instagram feed 1080×1350 (4:5), Story 1080×1920 (9:16).
- WhatsApp Business: Status 1080×1920 (9:16), foto Katalog 1080×1080 (1:1).
- **Instagram Story dan WhatsApp Business wajib memuat nomor WhatsApp reservasi kamar**: 0821-8903-3044 (+62 821-8903-3044).
  Tampilkan **kecil dan tidak mengganggu desain utama** (satu baris tipis semi-transparan). Di 9:16 letakkan ≥250 px dari bawah (zona aman kolom balasan). Platform lain (Google, Booking.com, feed) tanpa nomor di gambar.
