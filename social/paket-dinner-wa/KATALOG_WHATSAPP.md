# Katalog WhatsApp Business: Paket Dinner Menu Komplit

Gambar 1080 × 1080 (persegi 1:1) · 9 gambar (batas WhatsApp: 10 per item)
Gaya elegan makan malam: **foto makanan penuh** (tanpa logo/label yang menutupi hidangan), caption tipis ala editorial, kartu teks gelap-hangat dengan aksen keemasan (senada poster Paket Dinner). Gambar **tanpa harga**: harga hanya di kolom Harga.

---

## 1. Urutan gambar

| No | File | Isi |
|---|---|---|
| 1 | `wa-dinner-01.png` | **Sampul**: meja prasmanan, logo, "Menu *Komplit*" (foto utama/thumbnail) |
| 2 | `wa-dinner-02.png` | Disajikan *prasmanan*: Ditata rapi, siap dinikmati bersama |
| 3 | `wa-dinner-03.png` | Ikan *bakar*: Dibakar hangat, langsung dari dapur |
| 4 | `wa-dinner-04.png` | Udang *krispi*: Renyah di luar, manis di dalam |
| 5 | `wa-dinner-05.png` | Sate *ayam*: Bumbu meresap, dibakar sampai harum |
| 6 | `wa-dinner-06.png` | Cah *kangkung*: Segar, ditumis sederhana |
| 7 | `wa-dinner-07.png` | Tahu & *tempe*: Bumbu kecap manis-pedas |
| 8 | `wa-dinner-08.png` | Isi paket: 8 menu |
| 9 | `wa-dinner-09.png` | Sudah termasuk, minimal 20 orang & pesan H-1, cara pesan + nomor WhatsApp |

Foto dipotong rapat dari foto asli resolusi penuh (`src/`) supaya hidangan memenuhi bingkai; tanpa cap tanggal, tanpa wajah tamu, tanpa merek air mineral.

---

## 2. Isian item katalog (siap salin)

**Nama barang**
```
Paket Dinner Menu Komplit (Prasmanan)
```

**Harga**
```
150000
```
Mata uang: **IDR**. Harga **per orang**, sudah termasuk pajak 10%.

**Deskripsi**
```
Makan malam prasmanan di ruang indoor SunaRi untuk acara kantor, arisan, gathering, atau kumpul keluarga. Kamu cukup datang, sisanya biar kami.

Harga per orang, sudah termasuk pajak 10%.

MENU
• Ikan bakar
• Udang krispi
• Sate ayam
• Cah kangkung
• Tahu & tempe
• Nasi putih
• Air mineral
• Buah segar

SUDAH TERMASUK
• Ruang makan indoor yang nyaman
• Tiket masuk area gratis
• Parkir gratis
• Pelayanan hingga pukul 21.00 WITA

KETENTUAN
• Minimal 20 orang
• Pemesanan paling lambat H-1

CARA PESAN
Ketuk "Kirim pesan", lalu tulis tanggal acara, jumlah orang, dan jam kedatangan. Ceritakan rencana acaramu, kami bantu siapkan.

SunaRi Beach Resort · Pantai Sunari, Kepulauan Selayar
Where every day ends beautifully 🌅
```

**Link** (opsional, lokasi Google Maps)
```
https://maps.app.goo.gl/iUWWHNCT7Vyu4i537
```

**Kode barang** (opsional)
```
SUNARI-DINNER-KOMPLIT
```

**Koleksi** (opsional): buat koleksi **"Paket Makan & Acara"** lalu masukkan item ini, supaya terpisah dari koleksi kamar. Paket Menu Dinner & Menu Makan Siang bisa masuk koleksi yang sama nanti.

---

## 3. Cara menambahkan ke katalog

1. Buka aplikasi **WhatsApp Business**.
2. Android: **⋮ → Alat bisnis → Katalog**. iPhone: **Pengaturan → Alat bisnis → Katalog**.
3. Ketuk **Tambah item baru** (➕).
4. Ketuk **Tambah gambar**, pilih 9 gambar **berurutan 01 → 09**. Gambar pertama jadi foto utama.
5. Isi **Nama**, **Harga**, **Deskripsi**, **Link**, **Kode barang** dari bagian 2.
6. Ketuk **Simpan**. WhatsApp meninjau item (beberapa menit sampai 24 jam).
7. (Opsional) **Katalog → Tambah koleksi baru** → "Paket Makan & Acara" → pilih item ini.

---

## 4. Membagikan item katalog

- Buka item → **bagikan** → **Salin link** (format `https://wa.me/p/<ID-item>/6282189033044`).
- Pakai di **bio Instagram**, **stiker Tautan Story** Paket Dinner, **balasan cepat** `/dinner`, dan pesan siaran ke kantor/instansi.

**WA langsung pesan Paket Dinner (pesan sudah terisi):**
```
https://wa.me/6282189033044?text=Halo%20SunaRi%2C%20saya%20mau%20pesan%20Paket%20Dinner%20Menu%20Komplit.%0ATanggal%20acara%3A%20%0AJumlah%20orang%3A%20%0AJam%20kedatangan%3A%20%0ANama%20acara/instansi%3A%20
```

---

## 5. Catatan

- **Paket siap kirim (zip):** `./social/zip_paket_dinner_wa.sh` → `export/SunaRi_Paket_Dinner_Katalog_WhatsApp.zip` (9 gambar bernama `01_sampul.png` … `09_cara-pesan.png`, `DESKRIPSI_WHATSAPP.txt`, folder `pratinjau/`). Folder `export/` tidak di-commit; jalankan ulang skrip bila perlu.
- **`DESKRIPSI_WHATSAPP.txt`**: semua isian kolom katalog dalam teks polos (mudah disalin di HP), plus balasan cepat `/dinner` dan pesan siaran untuk membagikan item katalog. Bila deskripsi di dokumen ini diubah, ubah juga file teks itu.
- Bila harga berubah, cukup edit kolom **Harga** dan baris harga di deskripsi; gambar tidak perlu diganti.
- Bila menu atau caption berubah, edit bagian CONTENT di `social/build_paket_dinner_wa.py` lalu jalankan:
  `python3 social/build_paket_dinner_wa.py && node social/render_paket_dinner_wa.js && python3 social/export_paket_dinner_wa.py`
- Foto ikan bakar & cah kangkung diambil dari foto tamu (`assets/photos/paket-makan/09`); hanya bagian meja yang dipakai, wajah tidak terlihat.
