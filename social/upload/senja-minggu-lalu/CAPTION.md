# Senja Minggu Lalu: catatan tiga sore (9–11 Desember 2026)

Hanya foto senja minggu lalu. Hari dan jam di setiap slide diambil dari data EXIF foto. Gaya sama dengan "Di Balik Atap" (foto penuh, catatan berpanah, baris ikon dan tombol DM), dengan font Playfair Display + Montserrat dan palet Sunset Beach.

- Feed: 12 slide, 1080×1350 (4:5) PNG sRGB → `feed/`
- Story / WA Story: 12 frame, 1080×1920 (9:16) PNG sRGB → `story/`
- TikTok (mode foto, geser): 12 frame, 1080×1920 (9:16) PNG sRGB → `tiktok/`
- Caption: `CAPTION_FEED.txt` (Instagram), `CAPTION_TIKTOK.txt` (TikTok)
- Panduan unggah HD: `PANDUAN_UPLOAD_HD.txt`

## Alur
1. Hook: Jam berapa senja paling cantik? (senja/184, Rabu 18.02)
2. Rabu 18.01 · Duduk dulu, senja dimulai (185, bale tepi pantai)
3. Rabu 18.02 · Melangkah pelan ke tepi laut (182)
4. Rabu 18.03 · Semua menoleh ke arah yang sama (176)
5. Rabu 18.04 · Daun ketapang jadi bingkainya (175)
6. Rabu 18.13 · Matahari pamit, langit belum selesai (173)
7. Rabu 18.14 · Laut berubah jadi emas (feed 169, 9:16 170)
8. Rabu 18.20 · Waktunya pulang ke pantai (166)
9. Kamis 18.00 · Awan pecah jadi keemasan (164)
10. Jumat 18.05 · Satu meja, satu senja (163)
11. Jumat 18.09 · Lalu langit jadi merah muda (160)
12. CTA: Sore berikutnya, giliranmu (161, Jumat 18.07) + DM KAMI

## Catatan
- Foto senja/181 (ada anak kecil) tidak dipakai. Foto 186–189 tidak dipakai karena tanggalnya tidak bisa dipastikan (tanpa EXIF).
- Semua orang tampak dari belakang atau sebagai siluet; wajah tidak terlihat jelas.
- 9:16 aman untuk Story dan TikTok sekaligus: teks di dalam area atas 250 px, bawah 440 px, kanan 150 px. Slide dengan objek di bawah memakai teks dan bar di atas.
- Build: `python3 social/build_senja_minggu_lalu.py && node social/render_ig.js social/senja-minggu-lalu.html social/senja-minggu-lalu/render`, lalu `python3 social/export_1080.py --tanggal senja-minggu-lalu social/senja-minggu-lalu/render/*.png`
