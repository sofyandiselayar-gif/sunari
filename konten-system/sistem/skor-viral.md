# Rubrik Skor Viral (total 50)

Nilai setiap ide 1–5 per kriteria, lalu kalikan bobot.

| Kriteria | Bobot | Pertanyaan |
|---|---|---|
| Hook | x3 | Apakah orang berhenti scroll dalam 3 detik? |
| Kebaruan | x2 | Apakah akun resort lain jarang membuat ini? |
| Nilai simpan | x2 | Apakah orang akan menyimpan untuk nanti? |
| Nilai share | x2 | Apakah orang akan kirim ke teman/pasangan? |
| Kecocokan brand | x1 | Jujur, sesuai suara brand, menjual resort? |

Skor = (Hook×3 + Kebaruan×2 + Simpan×2 + Share×2 + Brand×1)  → maks 50

- ≥ 40 : produksi minggu ini (masuk bank ide, status "siap")
- 30–39: perbaiki hook/sudut pandang, nilai ulang (status "perbaiki", belum masuk antrean)
- < 30 : buang

(Satu ambang untuk semua command: 40. Jangan memakai angka lain.)

## Gerbang wajib (lolos/gagal, bukan skor)
Ide gagal walau skornya tinggi jika salah satu ini tidak terpenuhi:
1. Foto/video aslinya ada atau pasti bisa diambil (bukan janji kosong).
2. Tidak melanggar CLAUDE.md: tanpa harga kamar, soft selling, tanpa klaim superlatif tanpa bukti.
3. Semua fakta ada di data/fakta.md.
4. Wajah/anak/testimoni punya izin di data/izin.md (siluet aman).
5. Janji hook dibayar di isi.

Sebelum memberi skor final, minta subagent `kritikus` menilai secara
independen. Pakai skor terendah dari dua penilaian jika selisihnya > 5.
Jika data/pelajaran.md berisi pola terbukti, beri +3 pada ide yang memakainya.
Catatan: selama data/performa.csv < 20 baris bermetrik, pelajaran masih hipotesis;
jangan beri bonus +3 sebelum ada ≥ 3 contoh.
