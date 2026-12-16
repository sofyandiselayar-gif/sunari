# Seri Khusus: VIP Standard Bungalow

Sembilan foto VIP Standard Bungalow dengan desain yang sama seperti seri Standard: label cokelat Driftwood Deep, teks Shell Cream dua bahasa (Indonesia di atas, Inggris di bawah), panah putih melengkung, dan logo SunaRi di atas. Versi Booking.com berupa foto bersih (10 foto).

## Ukuran

| Folder | Ukuran | Isi | Untuk |
|---|---|---|---|
| `google/` | 1200×900 (4:3) | Berlabel ID/EN | **Google Business Profile: Posting** dan foto Produk |
| `google-foto/` | 1200×1200 (1:1) | Berlabel ID/EN | **Google Business Profile: tab Foto** (Kamar / Room) |
| `booking/` | 4000×3000, 4158×3119, 3806×2854 (4:3, lanskap) | **Bersih**, tanpa label, panah, atau logo. 10 foto | **Booking.com Extranet** (foto tipe kamar VIP Standard). Disarankan |
| `booking-label/` | 2992×2244 (4:3, lanskap) | Berlabel ID/EN, **tanpa logo, nomor slide, dan nomor WhatsApp** | Booking.com, versi coba atas permintaan pemilik |
| `instagram/` | 1080×1350 (4:5) | Berlabel ID/EN | Carousel feed Instagram dan Facebook |
| `story/` | 1080×1920 (9:16) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Instagram Story |
| `whatsapp-status/` | 1080×1920 (9:16) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Status WhatsApp Business |
| `whatsapp-katalog/` | 1080×1080 (1:1) | Berlabel ID/EN + **nomor WhatsApp reservasi** | Foto item Katalog WhatsApp Business |

**Nomor WhatsApp reservasi** (Story dan WhatsApp saja): satu baris tipis semi-transparan di bawah, sama seperti seri Standard: ikon telepon hijau kecil · "Reservasi kamar · Room reservation" · **0821-8903-3044**. Pada 9:16 diletakkan 270 px dari bawah (zona aman kolom balasan).

**Syarat Google Business Profile:** JPG/PNG, 10 KB–5 MB, rekomendasi minimal 720×720 px. Semua file `google/` dan `google-foto/` memenuhi syarat.

**Syarat Booking.com** (Partner Hub, diperbarui Agustus 2026):
- Lanskap, minimal 2048×1080 px, idealnya 4000×3000 px, maksimal 19 MB. Foto VIP Standard **sudah mencapai ukuran ideal** (foto sumber 4:3 beresolusi penuh, tanpa pembesaran). Foto terbesar 5 MB.
- Per tipe kamar minimal 4 foto kamar dan 1 foto kamar mandi. Seri ini punya 3 foto kamar (04–06), 4 foto teras/eksterior (01–03, 10), dan 3 foto kamar mandi (07–09). Syarat terpenuhi.
- Hindari watermark dan ilustrasi, jadi `booking/` dibuat bersih. `booking-label/` adalah versi coba atas permintaan pemilik dan bisa ditolak moderasi atau diturunkan urutannya. Label di tepi bisa terpotong di thumbnail.
- Foto sumber diambil dengan lensa sudut lebar. Bila Booking.com menolak karena efek fisheye, ambil ulang foto dengan lensa biasa.

**Pemandangan:** VIP Standard menghadap laut atau taman, tergantung unit. Foto teras di seri ini dari unit tepi pantai. Jangan menjanjikan pemandangan laut untuk semua unit; sebutkan "laut atau taman (sesuai unit)" saat tamu bertanya. Jumlah unit tiap pemandangan masih perlu dikonfirmasi (lihat `ota/DESKRIPSI_OTA_GOOGLE.md` bagian F).

Sumber desain: `gbp/desain/standard.py`, daftar `VIP_STANDARD`. Jalankan ulang:
`python3 gbp/desain/standard.py vip-standard && node gbp/desain/render_standard.js vip-standard`

Isi hanya memuat fasilitas yang sudah dikonfirmasi di `ota/DESKRIPSI_OTA_GOOGLE.md` atau terlihat jelas di foto. Harga tidak dicantumkan. Kamar mandi VIP Standard **tidak** ditulis bernuansa bambu (itu khusus Standard), dan tidak ada "lantai batu alam" (koreksi pemilik, lihat `CLAUDE.md`).

## Daftar foto dan label

Label yang titiknya terpotong di ukuran tegak (Story, Status) otomatis tidak ditampilkan.

| No | File | Label (ID / EN) | Foto sumber (`assets/photos/vip-standard-bungalow/`) |
|---|---|---|---|
| 1 | `01-rumah-panggung-rumbia.jpg` | Atap rumbia / Thatched roof · Rumah panggung / Stilt house · Teras pribadi / Private terrace · Taman tropis / Tropical garden | `01-eksterior-rumah-panggung.jpg` |
| 2 | `02-teras-menghadap-pantai.jpg` | Pemandangan laut / Sea view · Pantai Sunari / Sunari Beach · Atap kayu melengkung / Curved timber roof · Meja kayu / Wooden table · Lantai kayu / Wooden floor | `02-teras-view-pantai.jpg` |
| 3 | `03-teras-samping.jpg` | Meja & kursi kayu / Wooden table & chairs · Pemandangan laut / Sea view · Pohon kelapa / Coconut palms · Lantai kayu / Wooden floor | `03-teras-samping.jpg` |
| 4 | `04-king-bed.jpg` | AC / Air conditioning · Lampu dinding / Wall lights · Bantal ekstra / Extra pillows · Tirai blackout / Blackout curtains · Tempat tidur king / King bed · Meja samping / Side table | `05-kamar-sudut.jpg` |
| 5 | `05-kopi-teh-ac.jpg` | Atap kayu tinggi / High timber roof · AC / Air conditioning · Lampu dinding / Wall lights · Kopi/teh & kettle / Coffee/tea & kettle · Tempat tidur king / King bed | `06-kamar-depan.jpg` |
| 6 | `06-kamar-luas.jpg` | AC / Air conditioning · Lampu dinding / Wall lights · Tirai blackout / Blackout curtains · Bantal ekstra / Extra pillows · Tempat tidur king / King bed · Meja samping / Side table | `07-kamar-samping.jpg` |
| 7 | `07-wastafel-gantungan-baju.jpg` | Gantungan baju / Clothes rack · Cermin / Mirror · Wastafel / Washbasin · Meja wastafel kayu / Wooden vanity | `08-wastafel-gantungan.jpg` |
| 8 | `08-toilet.jpg` | Kamar mandi dalam / En-suite bathroom · Toilet duduk / Western toilet · Semprotan / Bidet spray | `09-toilet.jpg` |
| 9 | `09-shower-perlengkapan-mandi.jpg` | Shower · Perlengkapan mandi / Toiletries · Toilet duduk / Western toilet · Semprotan / Bidet spray | `10-kamar-mandi-shower.jpg` |
| 10 | `10-teras-view-laut.jpg` (hanya `booking/`, tanpa label) | – | `04-teras-view-laut.jpg` |

---

## A. Google Business Profile

### Foto (tab *Photos*)
Unggah `google-foto/02` sampai `09` ke kategori **Kamar / Rooms**, dan `google-foto/01` ke **Eksterior / Exterior**.

### Produk (tab *Products*)
- **Nama / Name:** VIP Standard Bungalow
- **Kategori produk:** Kamar / Rooms
- **Foto:** `google/01-rumah-panggung-rumbia.jpg` (atau `google/04-king-bed.jpg`)
- **Harga:** kosongkan
- **Tombol:** Pesan (tautan WhatsApp di `gbp/POSTING_GOOGLE_30.md`)
- **Deskripsi:**
```
Rumah panggung beratap rumbia di tepi Pantai Sunari, lebih luas dari Standard Bungalow. King bed, lampu dinding temaram, AC, Wi-Fi, set kopi dan teh dengan pemanas air, meja kerja/rias, tirai blackout, serta bantal dan selimut tambahan. Area wastafel dengan gantungan baju. Kamar mandi dalam dengan shower, toilet duduk, perlengkapan mandi, dan handuk. Teras pribadi dengan kursi santai, pemandangan laut atau taman (sesuai unit). Untuk 2 dewasa (maks. 3 dengan extra bed berbayar). Sarapan termasuk.

A thatched-roof stilt house by Sunari Beach, more spacious than the Standard Bungalow. King bed, soft wall lights, air conditioning, Wi-Fi, coffee/tea set with kettle, work/vanity desk, blackout curtains, and extra pillows and blankets. Washbasin area with clothes rack. En-suite bathroom with shower, western toilet, toiletries and towels. Private terrace with lounge chairs, sea or garden view (depending on unit). For 2 adults (max. 3 with a paid extra bed). Breakfast included.
```
Deskripsi Produk Google dibatasi 1.000 karakter. Teks dua bahasa di atas 983 karakter, jadi jangan ditambah lagi.

### Posting (jenis Update)
Tanpa nomor telepon, tautan, atau harga di teks; pakai tombol. Bahasa Inggris di bawah bahasa Indonesia dalam satu posting.

**1. Rumah panggung beratap rumbia** · foto `google/01` · tombol Pesan
```
Rumah panggung beratap rumbia, di tepi Pantai Sunari.

VIP Standard Bungalow dibangun bergaya rumah panggung dengan atap rumbia dan teras pribadi, dikelilingi taman tropis. Kamarnya lebih luas dibanding Standard Bungalow.

A thatched-roof stilt house on Sunari Beach.

The VIP Standard Bungalow is a stilt house with a thatched roof and a private terrace, surrounded by a tropical garden. It has more space than the Standard Bungalow.
```

**2. Teras menghadap pantai** · foto `google/02` · tombol Pesan
```
Buka pintu, langsung pantai.

Dari teras VIP Standard Bungalow di unit tepi pantai, laut biru dan pasir Pantai Sunari ada tepat di depan Anda. Teras kayu yang teduh untuk kopi pagi dan menunggu senja.

Open the door, there's the beach.

From the terrace of our beachfront VIP Standard units, the blue sea and the sand of Sunari Beach are right in front of you. A shady wooden terrace for morning coffee and waiting for sunset.
```

**3. Teras samping** · foto `google/03` · tombol Pelajari lebih lanjut
```
Meja untuk dua, pohon kelapa, dan laut.

Teras pribadi VIP Standard Bungalow dilengkapi meja dan kursi kayu. Tempat makan camilan sore sambil melihat ombak dari balik pohon kelapa.

A table for two, coconut palms and the sea.

The private terrace of the VIP Standard Bungalow has a wooden table and chairs. A spot for an afternoon snack while watching the waves through the palms.
```

**4. Tempat tidur king** · foto `google/04` · tombol Pesan
```
King bed dan lampu dinding yang temaram.

Kamar VIP Standard Bungalow bernuansa kayu, dengan king bed, tirai blackout, serta bantal dan selimut tambahan. Untuk 2 dewasa, bisa ditambah 1 extra bed (berbayar).

A king bed under soft wall lights.

The VIP Standard Bungalow is a warm wooden room with a king bed, blackout curtains, and extra pillows and blankets. For 2 adults, with room for 1 extra bed (paid).
```

**5. Kopi, teh, dan AC** · foto `google/05` · tombol Pesan
```
Seduh kopi sendiri, kapan saja.

Set kopi dan teh dengan pemanas air, AC, Wi-Fi, serta meja kerja/rias sudah tersedia di VIP Standard Bungalow. Atap kayunya tinggi, kamarnya lega.

Make your own coffee, any time.

A coffee/tea set with kettle, air conditioning, Wi-Fi and a work/vanity desk are ready in the VIP Standard Bungalow. High timber roof, plenty of space.
```

**6. Kamar yang lega** · foto `google/06` · tombol Pesan
```
Ruang lebih untuk bersantai.

VIP Standard Bungalow lebih luas dibanding Standard. King bed, meja samping, lampu dinding, dan tirai blackout untuk tidur nyenyak setelah seharian di pantai.

More room to unwind.

The VIP Standard Bungalow is larger than the Standard. King bed, side table, wall lights and blackout curtains for a good night's sleep after a day at the beach.
```

**7. Area wastafel** · foto `google/07` · tombol Pelajari lebih lanjut
```
Cermin, wastafel, dan gantungan baju.

Area wastafel VIP Standard Bungalow dilengkapi cermin, meja wastafel kayu, dan gantungan baju untuk merapikan pakaian selama menginap.

Mirror, washbasin and clothes rack.

The washbasin area of the VIP Standard Bungalow has a mirror, a wooden vanity and a clothes rack to keep your things tidy during your stay.
```

**8. Kamar mandi dalam** · foto `google/08` · tombol Pesan
```
Kamar mandi dalam yang bersih dan terang.

Toilet duduk dan semprotan, langsung terhubung dengan kamar. Perlengkapan mandi dan handuk bersih tersedia untuk setiap tamu.

A clean, bright en-suite bathroom.

Western toilet with bidet spray, connected directly to the room. Toiletries and fresh towels for every guest.
```

**9. Shower & perlengkapan mandi** · foto `google/09` · tombol Pesan
```
Datang cukup membawa baju.

Shower, perlengkapan mandi, dan handuk bersih sudah siap di VIP Standard Bungalow. Sarapan termasuk, layanan setrika tersedia atas permintaan.

Just bring your clothes.

Shower, toiletries and fresh towels are ready in the VIP Standard Bungalow. Breakfast is included, and ironing is available on request.
```

---

## B. Booking.com

Unggah `booking/01` sampai `10` ke tipe kamar **VIP Standard Bungalow** di Extranet (*Property* → *Photos*). Urutan yang disarankan: 04 (king bed) sebagai foto utama tipe kamar, lalu 06, 05, 02, 10, 03, 01, 07, 08, 09.

**Deskripsi tipe kamar (bila diminta):**
```
Rumah panggung beratap rumbia di tepi Pantai Sunari, lebih luas dari Standard Bungalow. King bed, lampu dinding temaram, AC, Wi-Fi, set kopi dan teh dengan pemanas air, meja kerja/rias, tirai blackout, serta bantal dan selimut tambahan. Area wastafel dengan gantungan baju. Kamar mandi dalam dengan shower, toilet duduk, perlengkapan mandi, dan handuk. Teras pribadi dengan kursi santai, pemandangan laut atau taman (sesuai unit). Sarapan termasuk.

A thatched-roof stilt house by Sunari Beach, more spacious than the Standard Bungalow. King bed, soft wall lights, air conditioning, Wi-Fi, coffee/tea set with kettle, work/vanity desk, blackout curtains, and extra pillows and blankets. Washbasin area with clothes rack. En-suite bathroom with shower, western toilet, toiletries and towels. Private terrace with lounge chairs, sea or garden view (depending on unit). Breakfast included.
```

---

## C. Instagram

Feed: unggah `instagram/01` sampai `09` berurutan sebagai satu carousel. Story: unggah `story/01` sampai `09` (sudah memuat nomor WhatsApp), tambahkan stiker Tautan berisi link WhatsApp dari `social/STORY_BOOKING.md`, lalu simpan ke Highlight kamar.

**Caption:**
```
VIP Standard Bungalow, rumah panggung beratap rumbia di tepi Pantai Sunari 🌴

Geser untuk melihat isinya:
1. Rumah panggung beratap rumbia
2. Teras menghadap pantai (unit tepi pantai)
3. Meja & kursi kayu di teras pribadi
4. King bed dengan lampu dinding temaram
5. Set kopi & teh, AC, Wi-Fi
6. Kamar lebih luas dari Standard
7. Area wastafel & gantungan baju
8. Kamar mandi dalam
9. Shower, perlengkapan mandi & handuk

Untuk 2 dewasa (maks. 3 dengan extra bed). Pemandangan laut atau taman, sesuai unit. Sarapan termasuk.
Reservasi: chat WhatsApp di bio.

—

VIP Standard Bungalow, a thatched-roof stilt house on Sunari Beach 🌴

Swipe to see inside:
1. Thatched-roof stilt house
2. Terrace facing the beach (beachfront units)
3. Wooden table & chairs on the private terrace
4. King bed under soft wall lights
5. Coffee & tea set, air conditioning, Wi-Fi
6. More space than the Standard
7. Washbasin area & clothes rack
8. En-suite bathroom
9. Shower, toiletries & towels

For 2 adults (max. 3 with an extra bed). Sea or garden view, depending on unit. Breakfast included.
Book via the WhatsApp link in our bio.

#SunaRiSelayar #PantaiSunari #Selayar #KepulauanSelayar #PenginapanSelayar #HotelSelayar #ResortSelayar #WisataSelayar #SulawesiSelatan #RumahPanggung #SelayarIslands #BeachBungalow
```

**Teks alternatif (aksesibilitas):**
```
VIP Standard Bungalow SunaRi Beach Resort: rumah panggung beratap rumbia, teras kayu menghadap Pantai Sunari, kamar kayu dengan king bed dan AC, area wastafel dengan gantungan baju, serta kamar mandi dalam dengan shower dan toilet duduk.

VIP Standard Bungalow at SunaRi Beach Resort: thatched-roof stilt house, wooden terrace facing Sunari Beach, wooden room with a king bed and air conditioning, washbasin area with clothes rack, and en-suite bathroom with shower and western toilet.
```

---

## D. WhatsApp Business

### Status
Unggah `whatsapp-status/01` sampai `09` berurutan. Keterangan (caption) per status:

| No | Keterangan |
|---|---|
| 1 | VIP Standard Bungalow: rumah panggung beratap rumbia 🌴 / Thatched-roof stilt house |
| 2 | Buka pintu, langsung pantai 🌊 / Open the door, there's the beach |
| 3 | Meja untuk dua di teras pribadi / A table for two on the private terrace |
| 4 | King bed, lampu dinding temaram / King bed, soft wall lights |
| 5 | Set kopi & teh, AC, Wi-Fi / Coffee & tea set, air conditioning, Wi-Fi |
| 6 | Lebih luas dari Standard / More space than the Standard |
| 7 | Area wastafel & gantungan baju / Washbasin area & clothes rack |
| 8 | Kamar mandi dalam / En-suite bathroom |
| 9 | Shower, perlengkapan mandi & handuk. Balas status ini untuk cek tanggal 💬 / Shower, toiletries & towels. Reply to check dates 💬 |

### Katalog (item: VIP Standard Bungalow)
- **Foto:** `whatsapp-katalog/04` (king bed) sebagai foto utama, lalu 01, 02, 03, 05, 06, 07, 08, 09 (maksimal 10 foto per item).
- **Nama:** VIP Standard Bungalow
- **Harga:** kosongkan (harga dikirim lewat chat)
- **Kode item:** VIP-STD-BGL
- **Deskripsi:**
```
Rumah panggung beratap rumbia di tepi Pantai Sunari, lebih luas dari Standard. King bed, lampu dinding, AC, Wi-Fi, set kopi & teh, tirai blackout, bantal & selimut ekstra, area wastafel dengan gantungan baju. Kamar mandi dalam dengan shower, toilet duduk, perlengkapan mandi & handuk. Teras pribadi, pemandangan laut atau taman (sesuai unit). Untuk 2 dewasa (maks. 3 dengan extra bed berbayar). Sarapan termasuk. Reservasi: 0821-8903-3044.

Thatched-roof stilt house on Sunari Beach, larger than the Standard. King bed, wall lights, air conditioning, Wi-Fi, coffee & tea set, blackout curtains, extra pillows & blankets, washbasin area with clothes rack. En-suite bathroom with shower, western toilet, toiletries & towels. Private terrace, sea or garden view (depending on unit). For 2 adults (max. 3 with a paid extra bed). Breakfast included. Booking: +62 821-8903-3044.
```
