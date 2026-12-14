---
description: Periksa konten sebelum posting terhadap aturan brand SunaRi
---

Periksa folder konten: $ARGUMENTS (mis. output/2026-12-10-senja-kayak).

1. Jalankan: python scripts/lint.py <folder>
2. Script memeriksa konten.json/reels.json dan caption.txt: harga kamar, klaim
   superlatif tanpa bukti, jumlah kata per slide, jumlah slide carousel, CTA terakhir,
   #sunarisunsetmoment, jumlah emoji, kutipan tanpa izin, foto berulang, foto ✂️/👤
   dari katalog, ejaan "SunaRi".
3. Perbaiki semua ERROR. Untuk WARNING, putuskan dan jelaskan alasannya.
4. Setelah bersih, buka lagi PNG hasil dan periksa visual (teks terpotong, kontras,
   logo menutupi objek). Laporkan hasil lint dan pemeriksaan visual.
