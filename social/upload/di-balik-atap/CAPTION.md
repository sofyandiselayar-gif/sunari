# Di Balik Atap: perawatan atap rumbia (behind the scene)

Gaya mengikuti referensi user (foto penuh, coretan garis putih, catatan berpanah, baris ikon dan tombol DM), dengan tema SunaRi: Playfair Display + Montserrat (tanpa font script), palet Sunset Beach.

- Feed: 15 slide, 1080×1350 (4:5) PNG sRGB → `feed/`
- Story / WA Story: 15 frame, 1080×1920 (9:16) PNG sRGB → `story/`
- TikTok (mode foto, geser): 15 frame, 1080×1920 (9:16) PNG sRGB → `tiktok/`
- Caption: `CAPTION_FEED.txt` (Instagram), `CAPTION_TIKTOK.txt` (TikTok)

## Versi HD (revisi 14 Des 2026)
- Teks lebih besar dan tebal (catatan 42 px, label 24 px, bar 22 px), bayangan teks tipis dan tegas, garis panah 4 px tanpa glow buram.
- Layout 9:16 aman untuk Story dan TikTok sekaligus: teks di dalam area atas 250 px, bawah 440 px, kanan 150 px (blok teks simetris 150 px kiri-kanan).
- Slide dengan objek di bawah (7, 8, 14) memakai teks di atas pada 9:16.
- Ikon yang melayang tanpa makna dibuang; kilau ditaruh di titik aksi; panah slide 2, 6 dan 9 diarahkan ke pekerja/lembar rumbia.
- Teks kecil dibagi seimbang (tanpa satu kata sendirian di baris terakhir).
- Render 2× lalu diperkecil LANCZOS + penajaman halus, ukuran tepat, sRGB.

## Alur
1. Hook: Ada orang di atas atap? (foto 01)
2. Satu bungalow sedang dirawat (04)
3. Lembar lama dilepas pelan (02)
4. Satu per satu, dengan tangan (03)
5. Tangga panjang, pijakan tenang (09)
6. Lembar baru naik ke atas (08)
7. Kerja berdua, saling menjaga (07)
8. Ember dan tali, kurir paling setia (05)
9. Disusun, lalu dirapatkan (10)
10. Ganti atap baru, masih terang (13)
11. Bagian bawah ikut dirapikan (11)
12. Hampir tak terdengar (19)
13. Atap alami, kamar terasa sejuk (VIP Superior 21, interior)
14. Semua atap kami rawat begini (17)
15. CTA: Rumah senjamu sudah siap (VIP Superior 01) + DM KAMI

## Catatan
- Foto dengan wajah staf yang jelas (06, 12, 14, 15, 16) tidak dipakai. Di 05 dan 10 wajah sebagian terlihat atau kecil; pastikan staf setuju sebelum unggah.
- Build: `python3 social/build_di_balik_atap.py && node social/render_ig.js social/di-balik-atap.html social/di-balik-atap/render`
