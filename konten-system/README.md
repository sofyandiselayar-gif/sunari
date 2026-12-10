# Sistem Konten SunaRi Beach Resort Selayar (untuk Claude Code)

Folder mandiri di dalam repo SunaRi. Repo induk (brand, assets, social) hanya dibaca.

## Pasang (sekali saja)
1. `cd konten-system`
2. `pip install pillow playwright` lalu `python -m playwright install chromium`
   (jika Chromium sudah ada: `export CHROMIUM_PATH=/path/ke/chromium`)
3. Pasang ffmpeg: Mac `brew install ffmpeg` · Windows `winget install ffmpeg` · Linux `sudo apt install ffmpeg`
4. Opsional foto iPhone: `pip install pillow-heif`
5. Taruh font brand di `brand/fonts/` (judul.ttf, judul-italic.ttf = Playfair Display;
   isi.ttf, isi-bold.ttf = Montserrat). Tanpa itu, render memakai font cadangan.
6. Lengkapi `[ISI]` di `data/fakta.md` dan `brand/brand-guide.md`.
7. Jalankan `claude` di folder ini.

## Pemakaian mingguan
- Senin   : /riset-tren, /kompetitor (2 minggu sekali), /ide, /kalender
- Memotret: lihat daftar bahan dari /ide → /seleksi mentah/sesi-xx (tambah --senja untuk golden hour)
- Sel–Jum : /produksi IDE-xxx → /caption → /lint → posting
- Minggu  : isi metrik di data/performa.csv (termasuk klik WA & DM) → /evaluasi

## Perbaikan dibanding blueprint awal
- Brand diambil dari `../brand/BRAND_GUIDE.md` (palet Sunset Beach, Playfair + Montserrat).
- Aturan akun dipasang: soft selling, tanpa harga kamar, #sunarisunsetmoment, CTA WhatsApp.
- Seleksi foto: mode `--senja`; bug tepi filter Laplacian diperbaiki (semua foto sebelumnya
  terlihat "tajam"); ambang burst lebih ketat; persentil buram hanya untuk sesi besar.
- Tambahan: /kalender, /caption, /lint, /repurpose, data/fakta.md, data/izin.md,
  kolom hasil bisnis di performa.csv, 3 persona di kritikus, satu ambang skor (40).

## Isi
CLAUDE.md · .claude/commands · .claude/agents/kritikus.md · brand/ · sistem/ ·
scripts/ (seleksi_foto, edit_foto, render, reels, lint) · template/gaya.css · data/
