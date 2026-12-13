---
description: Produksi satu ide dari bank ide menjadi konten siap upload
---

Produksi ide: $ARGUMENTS (ID dari data/bank-ide.md atau deskripsi singkat).

1. Ambil ide dari data/bank-ide.md. Baca brand/brand-guide.md, ../social/ATURAN_CAROUSEL.md,
   data/fakta.md dan data/izin.md. Semua fakta di konten HARUS berasal dari data/fakta.md.
2. Pilih foto terbaik dari mentah/ atau ../assets/photos/ (cek KATALOG_FOTO.md: ✂️ dipotong,
   👤 butuh izin, ❓ jangan dipromosikan) yang cocok (tanya jika tidak ada). Jika foldernya
   berisi banyak foto dan belum diseleksi, jalankan alur /seleksi dulu.
   Edit dulu dengan scripts/edit_foto.py (preset sesuai suasana foto).
   Untuk carousel/story, edit TANPA --logo (render.py menaruh logo di slide terakhir).
3. Buat sesuai format:
   - REELS: beat sheet per detik (0–3 hook, isi, penutup + CTA), teks layar,
     voiceover, saran durasi (7–15 detik untuk jangkauan). Jika klip/foto sudah
     ada di mentah/, tulis output/<tanggal>-<slug>/reels.json lalu jalankan
     `python scripts/reels.py output/<tanggal>-<slug>/reels.json`
     (format JSON ada di bagian atas scripts/reels.py). Klip pertama = hook,
     maksimal 3 detik. Buka cover.jpg dan beberapa frame untuk diperiksa.
     Jika klip belum ada, berikan daftar shot yang harus direkam.
     Audio tren: pengguna menambahkannya di aplikasi Instagram/TikTok saat upload.
   - CAROUSEL: 7–10 slide. Slide 1 = hook. Slide terakhir = tipe "cta".
     Variasikan tipe slide (foto, daftar, harga, kutipan, kuis, banding, cta);
     jangan memakai kombinasi yang sama dengan carousel sebelumnya.
     Tulis ke output/<tanggal>-<slug>/konten.json lalu render dengan
     `python scripts/render.py output/<tanggal>-<slug>/konten.json`
     (daftar tipe & isian ada di bagian atas scripts/render.py).
     Kutipan tamu harus asli dan tercatat di data/izin.md; jangan mengarang testimoni.
     Slide tipe `harga` hanya untuk biaya trip, TIDAK PERNAH tarif kamar.
   - STORY: 3–5 frame, render dengan "format": "story". Sisakan ruang kosong
     untuk stiker interaktif (polling/kuis/slider) dan sebutkan stiker yang disarankan.
4. Caption (soft selling): baris pertama = hook kedua; isi singkat; CTA WhatsApp
   0821-8903-3044; satu baris Inggris; maks 3 emoji; hashtag wajib #sunarisunsetmoment
   + 10–15 hashtag (campur besar, niche, lokal Selayar).
5. Buka setiap PNG hasil dan periksa sesuai aturan di CLAUDE.md. Jalankan
   `python scripts/lint.py output/<tanggal>-<slug>` dan perbaiki semua temuan.
6. Simpan caption ke output/<tanggal>-<slug>/caption.txt.
7. Tambahkan baris ke data/performa.csv (metrik dikosongkan), ubah status ide
   di bank ide menjadi "diproduksi".
8. Laporkan: lokasi file, jam posting yang disarankan, dan audio tren (jika ada).
