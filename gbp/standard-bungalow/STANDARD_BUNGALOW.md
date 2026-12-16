# Seri Khusus: Standard Bungalow

Enam foto Standard Bungalow. Versi berlabel memakai label cokelat Driftwood Deep, teks Shell Cream dua bahasa (Indonesia di atas, Inggris di bawah), panah putih melengkung yang menunjuk fasilitas, dan logo SunaRi di atas. Versi Booking.com berupa foto bersih.

## Ukuran

| Folder | Ukuran | Isi | Untuk |
|---|---|---|---|
| `google/` | 1200×900 (4:3) | Berlabel ID/EN | **Google Business Profile: Posting** dan foto Produk |
| `google-foto/` | 1200×1200 (1:1) | Berlabel ID/EN | **Google Business Profile: tab Foto** (Kamar / Room) |
| `booking/` | 2992×2244 (4:3, lanskap) | **Bersih**, tanpa label, panah, atau logo | **Booking.com Extranet** (foto tipe kamar Standard). Disarankan |
| `booking-label/` | 2992×2244 (4:3, lanskap) | Berlabel ID/EN, **tanpa logo, nomor slide, dan nomor WhatsApp** | Booking.com, versi coba atas permintaan pemilik |
| `instagram/` | 1080×1350 (4:5) | Berlabel ID/EN | Carousel feed Instagram dan Facebook |
| `story/` | 1080×1920 (9:16) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Instagram Story |
| `whatsapp-status/` | 1080×1920 (9:16) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Status WhatsApp Business |
| `whatsapp-katalog/` | 1080×1080 (1:1) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Foto item Katalog WhatsApp Business |

**Nomor WhatsApp reservasi** (Story dan WhatsApp saja): dibuat kecil agar tidak mengganggu foto, berupa satu baris tipis semi-transparan di bawah: ikon telepon hijau kecil · "Reservasi kamar · Room reservation" · **0821-8903-3044**. Pada ukuran 9:16 diletakkan 270 px dari bawah agar tidak tertutup kolom balasan Instagram/WhatsApp. Nomor diatur di `WA_LOKAL` pada `gbp/desain/standard.py`.

**Syarat Google Business Profile** (Bantuan Google): JPG/PNG, 10 KB–5 MB, rekomendasi minimal 720×720 px, minimum 250×250 px. Semua file di `google/` dan `google-foto/` sudah memenuhi syarat ini.

**Syarat Booking.com** (Partner Hub, *Understanding photo requirements*, diperbarui Agustus 2026):
- Hanya foto lanskap (horizontal), minimal 2048×1080 px, idealnya 4000×3000 px, maksimal 19 MB per foto.
- Hindari watermark, ilustrasi, kolase, filter berat, dan foto fisheye ekstrem. Karena itu versi Booking.com **tidak diberi label, panah, maupun logo**. Fasilitas kamar diisi lewat kolom fasilitas di Extranet, bukan ditulis di foto.
- Per tipe kamar: minimal 4 foto kamar dan 1 foto kamar mandi/toilet. Seri ini punya 3 foto kamar dan teras (01–03) serta 2 foto kamar mandi (04–05). Foto 06 (senja) diunggah sebagai foto properti/pemandangan, bukan foto kamar.
- File `booking/` dipotong dari foto asli 2992×2992 tanpa pembesaran, jadi belum mencapai 4000×3000. Untuk mencapainya perlu foto baru beresolusi lebih tinggi.
- **Versi `booking-label/`** dibuat atas permintaan pemilik. Panduan Booking.com menyebut watermark dan ilustrasi "sebaiknya dihindari" (*best avoided*), jadi foto ini bisa saja ditolak moderasi atau diturunkan urutannya. Booking.com juga memotong foto di thumbnail, jadi label di tepi (misalnya AC di atas, Lantai kayu di bawah) bisa terpotong. Saran: pakai `booking/` untuk foto utama, lalu coba 1–2 foto `booking-label/` dan cek tampilannya di halaman properti. Bila ditolak, ganti dengan versi bersih.
- Foto sumber diambil dengan lensa sudut lebar (garis tampak melengkung). Bila Booking.com menolak karena efek fisheye, ambil ulang foto dari sudut ruangan dengan lensa biasa.

Sumber desain: `gbp/desain/standard.py` (daftar `STANDARD_S`). Teks label (ID, EN), titik yang ditunjuk, posisi label, dan posisi potong diatur di daftar `S` (koordinat dalam % foto sumber). Label yang titiknya terpotong di suatu ukuran otomatis tidak ditampilkan. Jalankan ulang:
`python3 gbp/desain/standard.py && node gbp/desain/render_standard.js`

Isi hanya memuat fasilitas yang sudah dikonfirmasi di `ota/DESKRIPSI_OTA_GOOGLE.md` atau terlihat jelas di foto. Harga tidak dicantumkan. Tidak ada "lantai batu alam" (koreksi pemilik, lihat `CLAUDE.md`).

## Daftar foto dan label

| No | File | Label (ID / EN) | Foto sumber |
|---|---|---|---|
| 1 | `01-teras-menghadap-laut.jpg` | Atap kayu tinggi / High timber roof · Pemandangan laut / Sea view · Taman tropis / Tropical garden · Pintu teras / Terrace gate · Meja & bangku kayu / Wooden table & benches · Lantai kayu / Wooden floor | `standard-bungalow/01-teras-view-laut.jpg` |
| 2 | `02-queen-bed.jpg` | AC / Air conditioning · Atap tinggi / High ceiling · Bantal ekstra / Extra pillows · Tirai blackout / Blackout curtains · Tempat tidur queen / Queen bed · Meja samping / Side table | `standard-bungalow/02-kamar-sudut.jpg` |
| 3 | `03-ac-wifi.jpg` | AC / Air conditioning · Atap kayu tinggi / High timber roof · Meja kerja/rias / Work & vanity desk · Tirai / Curtains · Bantal / Pillows · Tempat tidur queen / Queen bed | `standard-bungalow/03-kamar-depan.jpg` |
| 4 | `04-kamar-mandi-bambu.jpg` | Cermin besar / Large mirror · Meja kayu / Wooden counter · Dinding bambu / Bamboo walls · Shower · Toilet duduk / Western toilet | `standard-bungalow/04-kamar-mandi-bambu.jpg` |
| 5 | `05-shower-perlengkapan.jpg` | Wastafel / Washbasin · Shower · Jendela / Window · Semprotan / Bidet spray · Toilet duduk / Western toilet · Meja wastafel kayu / Wooden vanity | `standard-bungalow/05-kamar-mandi-toilet.jpg` |
| 6 | `06-senja-dari-sini.jpg` | Matahari terbenam / Sunset · Kapal / Boat · Laut tenang / Calm sea | `senja/74-matahari-menyentuh-laut-kapal.jpg` |

---

## A. Google Business Profile

### Foto (tab *Photos*)
Unggah `google-foto/01` sampai `05` ke kategori **Kamar / Rooms**, dan `google-foto/06` ke **Eksterior / Exterior** atau **Pemandangan**.

### Produk (tab *Products*)
- **Nama / Name:** Standard Bungalow
- **Kategori produk:** Kamar / Rooms
- **Foto:** `google/01-teras-menghadap-laut.jpg`
- **Harga:** kosongkan
- **Tombol:** Pesan (tautan WhatsApp di `gbp/POSTING_GOOGLE_30.md`)
- **Deskripsi:**
```
Bungalow kayu yang sejuk dengan atap tinggi dan teras luas menghadap laut. Queen bed, AC, Wi-Fi, set kopi dan teh dengan pemanas air, meja kerja/rias, tirai blackout, serta bantal dan selimut tambahan. Kamar mandi dalam bernuansa bambu dengan shower, toilet duduk, perlengkapan mandi, dan handuk. Untuk 2 dewasa (maks. 3 dengan extra bed berbayar). Sarapan termasuk.

A cool wooden bungalow with a high ceiling and a spacious terrace facing the sea. Queen bed, air conditioning, Wi-Fi, coffee/tea set with kettle, work/vanity desk, blackout curtains, and extra pillows and blankets. En-suite bathroom with bamboo walls, shower, western toilet, toiletries and towels. For 2 adults (max. 3 with a paid extra bed). Breakfast included.
```
Deskripsi Produk Google dibatasi 1.000 karakter. Teks dua bahasa di atas 731 karakter.

### Posting (jenis Update)
Tanpa nomor telepon, tautan, atau harga di teks; pakai tombol. Bahasa Inggris ditulis di bawah bahasa Indonesia dalam satu posting.

**1. Teras menghadap laut** · foto `google/01` · tombol Pesan
```
Teras luas, kursi santai, dan laut di depan mata.

Standard Bungalow di SunaRi adalah bungalow kayu dengan atap tinggi dan teras pribadi yang menghadap laut. Tempat terbaik untuk kopi pagi dan obrolan sore.

A wide terrace, lounge chairs and the sea right in front of you.

The Standard Bungalow at SunaRi is a wooden bungalow with a high ceiling and a private terrace facing the sea. The best spot for morning coffee and late-afternoon chats.
```

**2. Tempat tidur queen** · foto `google/02` · tombol Pesan
```
Tidur nyenyak setelah seharian di pantai.

Kamar Standard Bungalow dilengkapi queen bed, tirai blackout, serta bantal dan selimut tambahan. Cocok untuk 2 dewasa, bisa ditambah 1 extra bed (berbayar).

Sleep well after a full day at the beach.

The Standard Bungalow has a queen bed, blackout curtains, and extra pillows and blankets. Ideal for 2 adults, with room for 1 extra bed (paid).
```

**3. AC & Wi-Fi** · foto `google/03` · tombol Pesan
```
Sejuk di dalam, tetap terhubung.

Standard Bungalow sudah dilengkapi AC, Wi-Fi, set kopi dan teh dengan pemanas air, serta meja kerja/rias. Pas untuk liburan santai atau kerja dari tepi pantai.

Cool inside, always connected.

The Standard Bungalow comes with air conditioning, Wi-Fi, a coffee/tea set with kettle, and a work/vanity desk. Perfect for a slow holiday or working from the beach.
```

**4. Kamar mandi bambu** · foto `google/04` · tombol Pelajari lebih lanjut
```
Dinding bambu, cermin besar.

Kamar mandi dalam Standard Bungalow dibuat bernuansa alami, dengan cermin besar dan meja kayu. Sederhana, bersih, dan menyatu dengan suasana pantai.

Bamboo walls, a large mirror.

The en-suite bathroom of the Standard Bungalow has a natural feel, with a large mirror and a wooden counter. Simple, clean and in tune with the beach.
```

**5. Perlengkapan mandi** · foto `google/05` · tombol Pesan
```
Datang cukup membawa baju.

Shower, toilet duduk, wastafel, perlengkapan mandi, dan handuk bersih sudah tersedia untuk setiap tamu Standard Bungalow.

Just bring your clothes.

Shower, western toilet, washbasin, toiletries and fresh towels are ready for every Standard Bungalow guest.
```

**6. Senja dari sini** · foto `google/06` · tombol Pesan
```
Dari teras ke tepi pantai, hanya beberapa langkah.

Setiap sore, matahari turun di atas laut tepat di depan SunaRi. Menginap di Standard Bungalow, sarapan termasuk, senja gratis setiap hari.

From the terrace to the shoreline, just a few steps.

Every evening the sun sets over the sea right in front of SunaRi. Stay in the Standard Bungalow: breakfast included, sunsets free every day.
```

---

## B. Booking.com

Unggah `booking/01` sampai `05` ke tipe kamar **Standard Bungalow** di Extranet (*Property* → *Photos*), urutan: 01 teras sebagai foto utama, lalu 02, 03, 04, 05. Unggah `booking/06` ke galeri properti dengan tag pemandangan/senja.

**Deskripsi tipe kamar (bila diminta):**
```
Bungalow kayu yang sejuk dengan atap tinggi dan teras luas menghadap laut. Queen bed, AC, Wi-Fi, set kopi dan teh, meja kerja/rias, tirai blackout, serta bantal dan selimut tambahan. Kamar mandi dalam bernuansa bambu dengan shower, toilet duduk, perlengkapan mandi, dan handuk. Sarapan termasuk.

A cool wooden bungalow with a high ceiling and a spacious terrace facing the sea. Queen bed, air conditioning, Wi-Fi, coffee/tea set, work/vanity desk, blackout curtains, and extra pillows and blankets. En-suite bathroom with bamboo walls, shower, western toilet, toiletries and towels. Breakfast included.
```

---

## C. Instagram

Feed: unggah `instagram/01` sampai `06` berurutan sebagai satu carousel. Story: unggah `story/01` sampai `06` (sudah memuat nomor WhatsApp), tambahkan stiker Tautan berisi link WhatsApp dari `social/STORY_BOOKING.md`, lalu simpan ke Highlight kamar.

**Caption:**
```
Standard Bungalow, rumah kecil Anda di tepi Pantai Sunari 🌅

Geser untuk melihat isinya:
1. Teras luas menghadap laut
2. Queen bed, bantal & selimut ekstra
3. AC, Wi-Fi, set kopi & teh
4. Kamar mandi bernuansa bambu dengan cermin besar
5. Shower, perlengkapan mandi & handuk
6. Senja, beberapa langkah dari teras

Untuk 2 dewasa (maks. 3 dengan extra bed). Sarapan termasuk.
Reservasi: chat WhatsApp di bio.

—

Standard Bungalow, your little home on Sunari Beach 🌅

Swipe to see inside:
1. Wide terrace facing the sea
2. Queen bed, extra pillows & blankets
3. Air conditioning, Wi-Fi, coffee & tea set
4. Bamboo-walled bathroom with a large mirror
5. Shower, toiletries & towels
6. Sunset, a few steps from the terrace

For 2 adults (max. 3 with an extra bed). Breakfast included.
Book via the WhatsApp link in our bio.

#SunaRiSelayar #PantaiSunari #Selayar #KepulauanSelayar #PenginapanSelayar #HotelSelayar #ResortSelayar #WisataSelayar #SulawesiSelatan #BungalowTepiPantai #SelayarIslands #BeachBungalow
```

**Teks alternatif (aksesibilitas):**
```
Interior dan teras Standard Bungalow SunaRi Beach Resort: teras kayu menghadap laut, kamar dengan queen bed dan AC, kamar mandi bernuansa bambu, dan senja di Pantai Sunari.

Interior and terrace of the Standard Bungalow at SunaRi Beach Resort: wooden terrace facing the sea, room with a queen bed and air conditioning, bamboo-walled bathroom, and sunset at Sunari Beach.
```

---

## D. WhatsApp Business

### Status
Unggah `whatsapp-status/01` sampai `06` berurutan. Keterangan (caption) per status:

| No | Keterangan |
|---|---|
| 1 | Standard Bungalow: teras luas menghadap laut 🌅 / Wide terrace facing the sea |
| 2 | Tempat tidur queen, bantal & selimut ekstra / Queen bed, extra pillows & blankets |
| 3 | AC, Wi-Fi, set kopi & teh / Air conditioning, Wi-Fi, coffee & tea set |
| 4 | Kamar mandi bernuansa bambu / Bamboo-walled bathroom |
| 5 | Shower, perlengkapan mandi & handuk / Shower, toiletries & towels |
| 6 | Senja di depan SunaRi. Balas status ini untuk cek tanggal 💬 / Sunset in front of SunaRi. Reply to check dates 💬 |

### Katalog (item: Standard Bungalow)
- **Foto:** `whatsapp-katalog/01` sebagai foto utama, lalu 02 sampai 05 (maksimal 10 foto per item).
- **Nama:** Standard Bungalow
- **Harga:** kosongkan (harga dikirim lewat chat)
- **Kode item:** STD-BGL
- **Deskripsi:**
```
Bungalow kayu dengan atap tinggi dan teras luas menghadap laut. Queen bed, AC, Wi-Fi, set kopi & teh, tirai blackout, bantal & selimut ekstra. Kamar mandi dalam bernuansa bambu dengan shower, toilet duduk, perlengkapan mandi & handuk. Untuk 2 dewasa (maks. 3 dengan extra bed berbayar). Sarapan termasuk. Reservasi: 0821-8903-3044.

Wooden bungalow with a high ceiling and a wide terrace facing the sea. Queen bed, air conditioning, Wi-Fi, coffee & tea set, blackout curtains, extra pillows & blankets. Bamboo-walled en-suite bathroom with shower, western toilet, toiletries & towels. For 2 adults (max. 3 with a paid extra bed). Breakfast included. Booking: +62 821-8903-3044.
```

