# Di Balik Atap: perawatan atap rumbia (behind the scene)

Gaya mengikuti referensi user (foto penuh, coretan garis putih, catatan berpanah, baris ikon dan tombol DM), dengan tema SunaRi: Playfair Display + Montserrat (tanpa font script), palet Sunset Beach.

- Feed: 15 slide, 1080×1350 (4:5) PNG sRGB → `feed/`
- Story/TikTok/WA: 15 frame, 1080×1920 (9:16) PNG sRGB → `story/`
- Caption feed: `CAPTION_FEED.txt`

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
