# Katalog WhatsApp Business: Traditional Massage

Gambar (unggah sesuai urutan nomor, folder `social/massage-wa/`):

| No | File | Isi |
|---|---|---|
| 1 | `wa-massage-01.png` | Sampul: pijat punggung, judul, durasi |
| 2 | `wa-massage-02.png` | Kepala & wajah: kulit kepala, pelipis, wajah & dahi |
| 3 | `wa-massage-03.png` | Tangan & lengan: telapak, jari, pergelangan, lengan |
| 4 | `wa-massage-04.png` | Telapak kaki: telapak, tumit, jari kaki |
| 5 | `wa-massage-05.png` | Detail paket: jam, durasi, layanan, termasuk, kontak |
Render ulang: `python3 social/build_massage_wa.py && node social/render_massage_wa.js`

### Set alternatif: gaya anotasi (folder `social/massage-wa-anotasi/`)
Foto penuh dengan catatan miring (Playfair Display italic) dan panah Golden Hour, mengikuti poster feed `social/massage-feed/`.
Render ulang: `python3 social/build_massage_wa_anotasi.py && node social/render_massage_wa_anotasi.js`

| No | File | Isi |
|---|---|---|
| 1 | `wa-anotasi-01.png` | Sampul: "Lelah seharian? saatnya dimanjakan", baris ikon info, WhatsApp |
| 2 | `wa-anotasi-02.png` | Kepala & wajah |
| 3 | `wa-anotasi-03.png` | Tangan & lengan |
| 4 | `wa-anotasi-04.png` | Telapak kaki |
| 5 | `wa-anotasi-05.png` | Detail paket (sama dengan `wa-massage-05.png`) |

Pakai **salah satu** set saja di katalog. Deskripsi & caption di bawah berlaku untuk keduanya.

### Story Instagram gaya anotasi (folder `social/story-massage-anotasi/`)
Lima frame 1080×1920 dengan isi yang sama seperti set anotasi di atas. Teks penting berada di antara y 250 dan 1670, jadi tidak tertutup tampilan Story.
Render ulang: `python3 social/build_massage_story_anotasi.py && node social/render_massage_story_anotasi.js`

| No | File | Isi |
|---|---|---|
| 1 | `story-anotasi-01.png` | Sampul: "Lelah seharian? saatnya dimanjakan", baris ikon info, tombol reservasi WhatsApp |
| 2 | `story-anotasi-02.png` | Kepala & wajah |
| 3 | `story-anotasi-03.png` | Tangan & lengan |
| 4 | `story-anotasi-04.png` | Telapak kaki |
| 5 | `story-anotasi-05.png` | Detail paket tanpa harga: jam, durasi, termasuk, khusus tamu menginap, WhatsApp |

Versi 1 gambar lengkap: `story-massage-lengkap.png` (folder yang sama). Isinya foto punggung dengan catatan berpanah, tiga area pijat (kepala & wajah, tangan & lengan, telapak kaki), durasi, jam layanan, daftar termasuk, "Khusus tamu menginap", harga 250K per orang, dan tombol reservasi WhatsApp.
Render ulang: `python3 social/build_massage_story_single.py && node social/render_massage_story_single.js`

Di frame 1 atau 5, tambahkan stiker tautan ke `wa.me/6282189033044` agar tamu bisa langsung chat. Jangan tulis harga di teks atau stiker Story.

### Sorotan (Highlight) Instagram (folder `social/highlight-massage/`)
Lima slide 1080×1920 yang menyambung (satu kanvas 5400 px dipotong lima; garis emas dan latar melintasi sambungan). Unggah berurutan 01 sampai 05 sebagai Story, lalu simpan ke Sorotan "Massage" dengan `sampul-sorotan-massage.png` sebagai sampul (model sama dengan sampul sorotan SunaRi lain: latar krem, cincin dan ikon Driftwood, label MASSAGE). Tanpa harga.
Render ulang: `python3 social/build_massage_highlight.py && node social/render_massage_highlight.js`

| No | File | Isi |
|---|---|---|
| 1 | `sorotan-massage-01.png` | Sampul: foto punggung, "Traditional Massage", ajakan geser |
| 2 | `sorotan-massage-02.png` | 01 Kepala & wajah |
| 3 | `sorotan-massage-03.png` | 02 Tangan & lengan |
| 4 | `sorotan-massage-04.png` | 03 Telapak kaki |
| 5 | `sorotan-massage-05.png` | Detail: durasi 60–90 menit, jam 15.00–21.00 WITA, full body, termasuk, reservasi |

## Isi item katalog
*Alat bisnis → Katalog → Tambah item*

**Nama item**
```
Traditional Massage · 60–90 menit
```

**Harga**
Kosongkan. Gambar, nama item, dan deskripsi katalog sengaja tidak mencantumkan harga; harga disampaikan saat tamu bertanya lewat chat (lihat balasan cepat `/massage`).

**Deskripsi**
```
Pijat tradisional seluruh tubuh untuk melepas lelah setelah seharian di pantai.

⏱ Durasi: 60–90 menit
🕒 Jam layanan: 15.00–21.00 WITA
💆 Termasuk: full body massage, minyak pijat, handuk bersih, teh hangat setelah sesi

Area pijat:
• Punggung & bahu
• Kepala & wajah: kulit kepala, pelipis, dahi
• Tangan & lengan: telapak, jari, pergelangan
• Telapak kaki: telapak, tumit, jari kaki
Tekanan bisa disesuaikan: lembut, sedang, atau kuat.

Khusus tamu yang menginap di SunaRi Beach Resort Selayar.
Reservasi lewat WhatsApp, sebutkan nama dan nomor kamar Anda.
```

**Kode item (opsional)**
```
SPA-TM-01
```

## Caption untuk Status / broadcast WhatsApp
```
Lepas lelah, sambut senja 🌅

Setelah seharian snorkeling atau bermain di pantai, saatnya tubuh beristirahat.
*Traditional Massage* di SunaRi Beach Resort Selayar:

💆 Full body massage 60–90 menit: punggung, bahu, kepala, tangan, hingga telapak kaki
🕒 Sore hingga malam, 15.00–21.00 WITA
✨ Termasuk minyak pijat, handuk bersih & teh hangat setelah sesi

Khusus tamu yang menginap.
Balas pesan ini dengan *nama & nomor kamar* untuk reservasi 🙏
```

## Balasan cepat (opsional), pintasan `/massage`
```
Terima kasih sudah tertarik dengan Traditional Massage SunaRi 🙏

💆 Full body massage 60–90 menit
🕒 Jam layanan 15.00–21.00 WITA
✨ Termasuk minyak pijat, handuk bersih & teh hangat
💰 Rp 250.000 per orang (khusus tamu menginap)

Mohon kirimkan:
1. Nama & nomor kamar
2. Jam yang diinginkan
3. Jumlah orang
4. Kondisi khusus (hamil, cedera, alergi), jika ada
```
