---
description: Seleksi ratusan foto satu sesi → foto terbaik + kandidat hook
---

Seleksi foto dari folder: $ARGUMENTS (opsional: jumlah, mis. "mentah/sesi-12 40")

## Tahap 1 — Saring teknis (script)
python scripts/seleksi_foto.py <folder> output/<tanggal>-seleksi-<nama-sesi> --jumlah <N, default 30> [--senja]
Pakai `--senja` untuk sesi golden hour/sunset/siluet: ambang gelap & highlight dilonggarkan
supaya foto senja tidak ikut ditolak. Foto sumber bisa dari mentah/ atau ../assets/photos/.
Script menolak foto buram, terlalu gelap, highlight terbakar, dan foto burst yang mirip
(menyimpan yang terbaik per kelompok). Foto asli tidak diubah.

## Tahap 2 — Kurasi visual (kamu)
Buka setiap lembar-kontak-*.jpg, lalu buka file aslinya di terpilih/ untuk foto yang
menjanjikan. Nilai seperti editor foto dan editor media sosial:

Kandidat HOOK (slide 1 / cover Reels) harus punya minimal 3:
- Subjek jelas dalam 1 detik (air toska, orang, villa, perahu, makanan)
- Kontras atau warna kuat yang tetap terlihat sebagai thumbnail kecil
- Ruang kosong untuk teks (langit, air, pasir) di atas atau bawah
- Emosi atau rasa penasaran (orang menikmati sesuatu, sudut tak biasa, "ini di mana?")
- Jujur dengan kondisi resort (tidak menyesatkan)

Juga kelompokkan:
- ISI CAROUSEL: foto pendukung yang bercerita (detail, suasana, fasilitas)
- STORY/REELS: foto vertikal atau yang aman di-crop 9:16 (subjek di tengah)
- BANDING: pasangan foto untuk slide "banding" (pagi vs sore, sebelum vs sesudah snorkel)
- LEWATI: lolos teknis tapi lemah (mata tertutup, horizon miring parah, objek mengganggu)

## Tahap 3 — Laporan
Tulis output/.../seleksi.md berisi:
1. 5 kandidat hook teratas: nama file, alasan (1 kalimat), hook teks yang cocok,
   format terbaik (feed/story/cover Reels), saran crop.
2. Daftar per kelompok di atas.
3. Ringkasan: jumlah dianalisis / ditolak / terpilih (dari hasil.csv).
4. Cocokkan dengan ide berstatus "siap" di data/bank-ide.md: foto mana cocok untuk ide mana.
Akhiri dengan tawaran: lanjut /edit-foto untuk foto terpilih atau /produksi ide yang cocok.
