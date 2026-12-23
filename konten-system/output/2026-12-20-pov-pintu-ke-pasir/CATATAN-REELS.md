# POV: Dari Pintu Bungalow ke Pasir (IDE-037)

Ada dua versi:
- **Versi 1 (siap posting sekarang):** rangkaian 6 foto asli SunaRi dengan zoom pelan dan transisi. Tidak ada klaim jam atau jarak.
- **Versi 2 (video POV asli + hitungan langkah):** menunggu klip dari lokasi. Lihat panduan rekam di bawah.

## Isi folder
| File | Untuk |
|---|---|
| `reels.mp4` | Reels IG dan TikTok, 1080x1920, 15,6 detik, tanpa musik (audio ditambahkan di aplikasi) |
| `cover.jpg` | Cover Reels. Teks ada di tengah, jadi tetap utuh saat dipotong 4:5 di grid profil |
| `frame/01–06.jpg` | Gambar diam tiap adegan (cadangan, atau untuk carousel TikTok mode foto) |
| `story/01–03.jpg` | Story 3 frame, semua frame memuat WhatsApp |
| `caption.txt`, `alt.txt` | Caption IG dan teks alternatif |

## Cara unggah
**Instagram Reels**
1. Unggah `reels.mp4`. Di "Edit cover", pilih **Tambahkan dari galeri** lalu pilih `cover.jpg`.
2. Tambahkan audio di aplikasi: suara ombak, atau lagu akustik yang tenang dengan volume rendah.
3. Tempel `caption.txt`. Pastikan "Unggah dengan kualitas tertinggi" aktif.

**TikTok**
1. Unggah `reels.mp4` dan pilih audio yang tenang (bisa suara yang sedang naik, asal pelan).
2. Jangan tambahkan teks TikTok di bawah. Teks dalam video sudah berada di zona aman.
3. Caption pendek:
   > POV: buka pintu bungalow, lalu ikuti jalan batu ini sampai tepi laut 🌴 Simpan untuk liburanmu. Info: WA 0821-8903-3044
   > #sunarisunsetmoment #selayar #pov #wisataselayar #sunaribeachresort #liburanselayar #pantaiselayar #tamanresort

**Story**
- Frame 1: tempel **stiker Pertanyaan** ("Berapa langkah?") di y ±1050–1400, di atas meja taman. Balas jawaban tamu setelah pemilik menghitung langkah aslinya (lihat versi 2). Jangan menebak angkanya.
- Frame 2: unggah setelah Reels tayang, lalu tambahkan Reels itu ke story (ikon pesawat kertas → Tambahkan ke story) atau pakai stiker tautan.
- Frame 3: CTA penutup.

Catatan: keenam foto berasal dari titik-titik berbeda di SunaRi. Videonya adalah rangkaian suasana, bukan rekaman satu jalur yang sama. Karena itu teksnya tidak menyebut jarak, jumlah langkah, atau jam.

---

## Versi 2: panduan rekam video POV asli

**Yang perlu dicatat dulu (masuk `data/fakta.md` sebelum diposting):**
- Bungalow mana yang dipakai: [ISI: tipe/nomor bungalow]
- Jumlah langkah biasa dari pintu sampai menginjak pasir: [ISI]. Hitung dua kali dengan jalan biasa, lalu pakai angka rata-ratanya.

**Cara merekam dengan HP**
1. Waktu: pagi sekitar 06.30–08.00 (cahaya lembut), atau sore sekitar 17.00. Matahari Desember terbenam 18.01–18.15.
2. Pengaturan: video 4K 30 fps (atau 1080p 60 fps), lensa 1x, stabilisasi aktif (Super Steady / Action mode).
3. Pegang HP setinggi dada, menghadap depan. Berjalan pelan dengan langkah biasa.
4. Mulai dari tangan yang membuka pintu (cukup tangan). Rekam satu kali tanpa putus sampai kaki menginjak pasir, lalu angkat kamera pelan ke arah laut selama 3 detik.
5. Ulangi 3 kali dan kirim yang paling stabil.
6. Biarkan suara asli (langkah, burung, ombak). Jangan bicara saat merekam.
7. Sebelum merekam, cek jalur: tidak ada wajah tamu, selang air, alat kerja, atau sampah. Rekam setelah taman disapu.
8. Kirim file asli lewat Google Drive atau WhatsApp **sebagai Dokumen**, supaya tidak dikompres.

**Naskah versi 2 (15 detik)**
| Detik | Gambar | Teks di layar (y 280–1440, kiri) |
|---|---|---|
| 0–2 | Tangan membuka pintu | "Tebak berapa langkah dari kamar ke laut" |
| 2–4 | Turun tangga teras | penghitung: "12 langkah…" (angka sesuai video) |
| 4–9 | Jalan batu, kamboja, bougenvil | penghitung terus naik |
| 9–11 | Kaki menginjak pasir | "[ISI] langkah." (angka besar, berhenti) |
| 11–15 | Kamera naik ke laut | "Simpan untuk liburanmu" + "Tag orang yang mau kamu ajak" + WhatsApp 0821-8903-3044 |

Setelah klip masuk, simpan di `mentah/<tahun-bulan>-pov-pintu-ke-pasir/`. Versi 2 bisa dirakit dengan `scripts/reels.py` atau `build.py` folder ini.
