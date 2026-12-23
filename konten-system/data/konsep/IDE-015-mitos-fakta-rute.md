# IDE-015 · Mitos vs Fakta: "Selayar susah dijangkau?" (naskah carousel lengkap, v2)

Sumber ide: ide-marketing-sunari.md no. 27 + 34 (mitos vs fakta / salah kaprah).
Pilar: Tips trip · Format: carousel feed **10 slide** 1080x1350 (+ story 6 frame).
Skor perkiraan: Hook 4 · Kebaruan 4 · Simpan 5 · Share 4 · Brand 5 → **43/50** (siap).
Tujuan: calon tamu yang ragu karena "jauh" menyimpan post ini, mengirim ke teman seperjalanan,
lalu bertanya rute lewat WhatsApp.

## Kenapa cocok
- Keraguan terbesar calon tamu dari luar Sulsel: kalau rute terasa rumit, mereka batal sebelum melihat senjanya.
- Konten rute langkah demi langkah termasuk konten yang paling disimpan (social/ATURAN_CAROUSEL.md poin 5).
- Menjual SunaRi secara halus: setiap jawaban berakhir di "kami bantu", bukan "pesan sekarang".

## Fakta yang dipakai
| Fakta | Angka / isi | Sumber |
|---|---|---|
| Jalan menuju Selayar dari Makassar | 3: udara · darat + feri · kapal langsung | location-carousel/index.html |
| Sultan Hasanuddin → Bandara H. Aroeppala | ±45 menit | location-carousel |
| Jadwal penerbangan | menyesuaikan maskapai, disarankan cek H-7 | location-carousel |
| Bandara H. Aroeppala → SunaRi | ±10–15 menit (mobil) | location-carousel |
| Terminal Malengkeri → Pelabuhan Bira | ±4–5 jam | location-carousel |
| Feri Bira → Pamatata (ASDP) | ±2 jam, jadwal pagi & siang | location-carousel |
| Pamatata → SunaRi | ±1–1,5 jam | location-carousel |
| Sleeper bus Makassar–Selayar | tiket bus sudah termasuk penyeberangan feri | services/01 + pemilik, 2026-12-15 |
| KM Dharma Kartika III Makassar → Benteng | ±10–11 jam, berangkat malam tiba pagi, tidak setiap hari (cek PT DLU) | location-carousel |
| Pelabuhan Benteng → SunaRi | ±20–30 menit | location-carousel |
| Shuttle lokal SunaRi | jemput/antar Aroeppala · Benteng · Pamatata; kendaraan privat, sopir, BBM & parkir termasuk | services/01 |
| Kapasitas | 1 mobil maks. 4 tamu + 4 koper sedang | services/01 |
| Transfer Makassar ↔ SunaRi | mobil privat langsung (termasuk feri) atau bus premium + shuttle | services/01 |
| Check-in / check-out | 14.00 / 12.00 WITA | services/01 |
| Pesawat tiba di Selayar | pagi | pemilik, 2026-12-14 |
| Titip barang sebelum check-in | boleh, bila kamar belum siap; setelah itu tamu bisa lanjut land tour | pemilik, 2026-12-14 |
| Atur transportasi Makassar → Selayar | SunaRi bisa mengatur seluruh perjalanan dari Makassar sampai Selayar | pemilik, 2026-12-14 |
| Senja Desember | 18.01 (1 Des) – 18.15 (akhir Des) WITA | data/fakta.md |

**Tidak dipakai di slide:** harga tiket pesawat/kapal ([ISI] di fakta.md) dan tarif transfer (boleh secara aturan
karena bukan tarif kamar, tapi sengaja tidak dipakai agar tetap soft selling; arahkan ke WhatsApp).

**Perlu dicek pemilik sebelum produksi:**
1. Batas konfirmasi jemputan: location-carousel menulis **H-2**, dokumen tarif transfer menulis **H-1**. Mana yang berlaku?
2. Aroeppala → SunaRi ±10–15 menit masih benar?
3. Jadwal feri pagi & siang dan KM Dharma Kartika III masih berlaku Desember 2026?

## Pilihan hook (slide 1)
- A [Mitos] "Selayar susah dijangkau? Geser, ini faktanya." ← rekomendasi
- B [Angka] "45 menit dari Makassar. Lalu senja."
- C [Pertanyaan] "Katanya ke Selayar harus naik kapal semalaman?"

## Sistem visual
- Slide mitos memakai pola tetap: label kecil **MITOS** (coret tipis, Driftwood) di atas, lalu **FAKTA** (Coral #FF8A5C)
  dengan teks besar Playfair. Pola yang berulang membuat orang paham dan terus menggeser.
- Slide rute memakai peta `../assets/maps/` (sudah bergaya SunaRi), kartu Shell Cream di bawah agar label peta tidak tertutup.
- Slide foto memakai foto asli dari `mentah/` lewat render_hq (data-mentah), teks di area langit/air, tidak menutupi objek.
- Nomor kecil "02/10" di pojok; logo tidak di slide 1.
- Ukuran teks: isi ≥ 30 px, label ≥ 17 px, kicker ≥ 23 px (aturan 17).

---

## Naskah per slide

### Slide 1 · Hook
- **Visual:** foto `mentah/2026-12-unggahan-15des/tanpajam-gazebo-meja-senja.jpg` (senja dari dalam gazebo, unggahan pemilik 15 Des).
- **Kicker:** Mitos vs Fakta · Rute ke SunaRi
- **Teks besar:** Selayar susah dijangkau? *Geser, ini faktanya.*
- **Teks kecil:** Geser →
- **Catatan:** teks di langit atas, matahari tetap terlihat utuh.
- **Alt:** Senja jingga dilihat dari dalam gazebo kayu SunaRi, meja kayu menghadap laut, dengan tulisan "Selayar susah dijangkau? Geser, ini faktanya."

### Slide 2 · Jawaban langsung (sama kuat dengan slide 1)
- **Visual:** peta `../assets/maps/03_tiga_rute.png`.
- **Label:** MITOS: "Cuma bisa lewat laut."
- **Teks besar:** FAKTA: ada *3 jalan* dari Makassar.
- **Kartu (3 baris):** ① Udara · tercepat  ② Darat + feri · lewat pemandangan  ③ Kapal langsung · tanpa transit
- **Catatan:** warna nomor rute mengikuti peta (① #E8674A ② #2B8289 ③ #D8932D).
- **Alt:** Peta tiga rute dari Makassar ke Selayar: pesawat, darat dan feri, serta kapal langsung.

### Slide 3 · Rute udara
- **Visual:** peta `../assets/maps/04_rute1_pesawat.png`.
- **Label:** MITOS: "Terbangnya lama."
- **Teks besar:** FAKTA: Makassar–Selayar *±45 menit* di udara.
- **Kartu:** Sultan Hasanuddin → H. Aroeppala · ±45 menit
- **Teks kecil:** Jadwal mengikuti maskapai, cek dari H-7 ya.
- **Alt:** Peta rute pesawat Makassar ke Bandara H. Aroeppala Selayar, sekitar 45 menit.

### Slide 4 · Tiba pagi, langsung jalan
- **Visual:** foto jalan setapak menuju pantai, `../assets/photos/malam/22-jalan-setapak-ke-pantai.jpg` atau
  `../assets/photos/senja/36-jalan-setapak-taman-golden.jpg` (orang kecil/siluet).
- **Label:** MITOS: "Tiba pagi, harus menunggu check-in."
- **Teks besar:** FAKTA: *titip barang* di resort, lalu lanjut land tour.
- **Kartu (3 langkah):** Pesawat tiba pagi · bandara ke SunaRi ±10–15 menit · titip barang, jalan-jalan dulu
- **Teks kecil:** Kamar belum siap? Tenang, kopermu aman bersama kami.
- **Catatan:** pengganti versi lama "Mendarat siang, check-in 14.00" (permintaan pemilik 2026-12-14).
- **Alt:** Jalan setapak batu di SunaRi menuju pantai saat golden hour; tamu yang tiba pagi bisa menitipkan barang lalu ikut land tour.

### Slide 5 · Rute darat + feri
- **Visual:** peta `../assets/maps/05_rute2_darat_feri.png`.
- **Label:** MITOS: "Jalur darat bikin capek."
- **Teks besar:** FAKTA: anggap saja *road trip* lewat laut.
- **Kartu (garis waktu 3 langkah):**
  1. Terminal Malengkeri → Pelabuhan Bira · ±4–5 jam
  2. Feri Bira → Pamatata (ASDP) · ±2 jam
  3. Pamatata → SunaRi · ±1–1,5 jam
- **Teks kecil:** Feri tersedia jadwal pagi & siang.
- **Alt:** Peta rute darat Makassar ke Bira, feri ke Pamatata, lalu mobil ke SunaRi.

### Slide 6 · Sleeper bus (pilihan santai)
- **Visual:** foto sleeper bus unggahan pemilik, `mentah/2026-12-transportasi/15des-0706-sleeper-bus.jpg`.
- **Label:** MITOS: "Lewat darat harus nyetir sendiri."
- **Teks besar:** FAKTA: ada *sleeper bus* sampai Selayar.
- **Teks kecil:** Sleeper bus Makassar → Selayar, tiket sudah termasuk feri. Tinggal rebahan, nikmati jalannya.
- **Alt:** Deretan sleeper bus terparkir di bawah atap pool bus.

### Slide 7 · Kapal langsung (slide jujur)
- **Visual:** peta `../assets/maps/06_rute3_kapal_laut.png`.
- **Label:** MITOS: "Kapal ke Selayar ada tiap hari."
- **Teks besar:** FAKTA: kapal langsung *tidak tiap hari*. Cek dulu, ya.
- **Kartu:** KM Dharma Kartika III · Makassar → Benteng · ±10–11 jam (berangkat malam, tiba pagi) ·
  Benteng → SunaRi ±20–30 menit
- **Teks kecil:** Tidur di laut, bangun di Selayar.
- **Catatan:** slide ini sengaja mengakui kekurangan; itu yang membuat slide lain dipercaya.
- **Alt:** Peta rute kapal langsung dari Pelabuhan Makassar ke Pelabuhan Benteng, Selayar.

### Slide 8 · Transportasi kami atur
- **Visual:** [ISI: foto mobil resort di gerbang/parkiran, tanpa wajah; minta pemilik]. Cadangan: peta
  `../assets/maps/07_pulau_selayar.png` dengan tiga titik jemput.
- **Label:** MITOS: "Sampai Selayar, cari transport sendiri."
- **Teks besar:** FAKTA: *kami atur* dari Makassar sampai Selayar.
- **Kartu:** Dari Makassar, atau jemput di Aroeppala · Benteng · Pamatata
- **Teks kecil:** Mobil privat dengan sopir; 1 mobil untuk 4 tamu + 4 koper.
- **Alt:** Ajakan bahwa SunaRi bisa mengatur transportasi dari Makassar sampai Selayar; peta Pulau Selayar dengan titik penjemputan di Bandara Aroeppala, Pelabuhan Benteng, dan Pelabuhan Pamatata.

### Slide 9 · Pilih jalanmu (slide yang membuat orang menyimpan)
- **Visual:** latar Shell Cream polos dengan ikon garis tipis (tanpa foto), gaya kartu ringkasan.
- **Kicker:** Simpan untuk rencana tripmu
- **Teks besar:** Pilih jalanmu.
- **Tiga baris:**
  - Mau cepat → *pesawat* ±45 menit
  - Mau lihat laut → *darat + feri*
  - Mau tidur di jalan → *kapal malam*
- **Teks kecil:** Tidak mau repot memilih? Biar kami atur dari Makassar.
- **Alt:** Ringkasan memilih rute ke SunaRi: pesawat untuk cepat, darat dan feri untuk pemandangan, kapal malam untuk tidur di perjalanan.

### Slide 10 · CTA
- **Visual:** foto `mentah/2026-12-senja-minggu-lalu/09des-1803-daun-kelapa-matahari.jpg` (matahari menyentuh laut, daun kelapa di depan; 9 Des 18.03).
- **Teks besar:** Perjalanannya kami bantu. *Senjanya menunggumu.*
- **Tiga baris CTA:** Simpan untuk liburanmu · Tag orang yang mau kamu ajak · WhatsApp 0821-8903-3044
- **Teks kecil:** SunaRi Beach Resort Selayar · Jl. Poros Benteng – Appatana KM 14
- **Alt:** Matahari menyentuh laut di Pantai Sunari, dibingkai daun kelapa, dengan ajakan menyimpan post dan nomor WhatsApp.

---

## Caption
```
Selayar jauh? Dari Makassar cuma ±45 menit terbang, lalu ±10–15 menit ke pantai kami. 🌴
Pesawat tiba pagi dan kamar belum siap? Titip saja barangmu di resort, lalu lanjut land tour dulu.

Lebih suka lewat darat? Ada feri Bira–Pamatata ±2 jam, bahkan sleeper bus yang tiketnya sudah termasuk feri.
Mau tidur di perjalanan? Ada kapal malam langsung ke Benteng, tapi tidak setiap hari, jadi cek jadwalnya dulu ya.

Bingung pilih yang mana? Kirim tanggal dan kota keberangkatanmu ke WhatsApp 0821-8903-3044.
Kami bisa atur transportasimu dari Makassar sampai Selayar, atau jemput di bandara dan pelabuhan. 🌅

Simpan dulu, biar liburanmu tinggal berangkat. Tag teman yang selalu bilang "Selayar itu jauh".

Getting to Selayar is easier than you think: three routes from Makassar, and we can arrange your whole trip there.

#sunarisunsetmoment #selayar #kepulauanselayar #sulawesiselatan #wisataselayar #pantaiselayar
#liburanselayar #travelsulawesi #explorselayar #sunaribeachresort #ruteselayar #makassar
```

## Story pendamping (6 frame, 1080x1920)
1. Kuis: "Makassar–Selayar naik pesawat berapa lama?" (30 menit / 45 menit / 2 jam)
2. Jawaban: "±45 menit" + peta rute udara
3. "3 jalan ke Selayar" + peta tiga rute
4. "Kapal langsung tidak tiap hari, cek dulu ya" + peta rute kapal
5. "Tiba pagi? Titip barang, lanjut land tour" + "Kami atur dari Makassar sampai Selayar"
6. CTA: stiker tautan WhatsApp "Tanya rute terbaikmu" + stiker "bagikan ke teman"

## Catatan posting
- Waktu: malam hari kerja (orang merencanakan liburan), jangan di hari yang sama dengan carousel lain.
- Lagu: pilih lagu tren yang tenang langsung di aplikasi.
- Balas komentar "jauh ya" dengan slide 9 (pilih jalanmu), bukan dengan tarif.
- Setelah diposting, catat di data/performa.csv sebagai IDE-015.
- Produksi: build.py + carousel.html di output/<tanggal>-mitos-fakta-rute/, ekspor `scripts/render_hq.py --ukuran 1080x1350`, lalu /lint.
