# SunaRi's Drinks: Seri Story Menu Minuman

Seri story Instagram dan TikTok untuk menu minuman Resto SunaRi. Layout-nya diambil dari contoh menu "MILK BAR": judul besar, nama produk dengan deskripsi italic, dan garis putus-putus yang turun ke tiap gelas. Semua tipografi memakai gaya SunaRi.

## File hasil

Semua file PNG, 1080x1920 (9:16), sRGB.

| Story | File | Foto asli |
|---|---|---|
| Green Tea · Orange Juice · Milk Tea | `story-tiga-minuman/sunari-drinks-story-1080x1920.png` | `assets/photos/resto/green-tea-orange-milk-tea.jpg` |
| Coklat Milk Shake | `story-coklat-milkshake/sunari-coklat-milkshake-story-1080x1920.png` | `assets/photos/resto/coklat-milkshake-2-gelas.jpg` |
| Ice Tea · Ice Lemon Tea | `story-es-teh/sunari-es-teh-story-1080x1920.png` | `assets/photos/resto/es-teh-lemon-tea.jpg` |
| Coffee Milk | `story-coffee-milk/sunari-coffee-milk-story-1080x1920.png` | `assets/photos/resto/coffee-milk.jpg` |
| Black Coffee | `story-black-coffee/sunari-black-coffee-story-1080x1920.png` | `assets/photos/resto/black-coffee.jpg` |
| Dragon Fruit Juice | `story-dragon-fruit/sunari-dragon-fruit-story-1080x1920.png` | `assets/photos/resto/dragon-fruit-juice.jpg` |
| Mango Juice | `story-mango/sunari-mango-story-1080x1920.png` | `assets/photos/resto/mango-juice.jpg` |
| Ice Coffee Milk | `story-ice-coffee-milk/sunari-ice-coffee-milk-story-1080x1920.png` | `assets/photos/resto/ice-coffee-milk.jpg` |

## Teks per produk

| Produk | Deskripsi | Manfaat | Mood |
|---|---|---|---|
| Orange Juice | Fresh, Sweet Orange | Sumber vitamin C | Badan lagi drop? Pesan ini. |
| Green Tea | Creamy, Fresh Green Tea | Antioksidan, bikin rileks | Lagi overthinking? Pesan ini. |
| Milk Tea | Creamy, Black Tea & Milk | Teh hitam, bantu fokus | Deadline numpuk? Pesan ini. |
| Coklat Milk Shake | Creamy, Dark Chocolate | Kakao, bikin mood naik | Lagi bad mood? Pesan ini. |
| Ice Tea | Fresh, Classic Iced Tea | Antioksidan teh | Lagi gerah? Pesan ini. |
| Ice Lemon Tea | Fresh, Tea & Lemon | Vitamin C dari lemon | Butuh fresh start? Pesan ini. |
| Coffee Milk | 100% biji kopi Robusta murni, dipanen langsung dari petani lokal Lampung | Bikin melek & fokus | Ngantuk berat? Pesan ini. |
| Black Coffee | 100% biji kopi Robusta murni, dipanen langsung dari petani lokal Lampung | Kafein alami, bikin semangat | Lagi mager? Pesan ini. |
| Dragon Fruit Juice | Fresh, Red Dragon Fruit | Antioksidan & serat alami | Butuh glow up? Pesan ini. |
| Mango Juice | Fresh, Sweet Mango | Vitamin A & C, sehat mata | Mata capek scrolling? Pesan ini. |
| Ice Coffee Milk | 100% biji kopi Robusta murni, dipanen langsung dari petani lokal Lampung | Kafein alami, dingin & bikin seger | Gerah plus ngantuk? Pesan ini. |

Aturan teks:
- Pada minuman teh, manfaat yang ditonjolkan adalah manfaat tehnya.
- Mood memakai bahasa Gen Z dan harus nyambung dengan manfaat.
- Harga tidak ditampilkan.
- Klaim manfaat hanya dipakai kalau bahannya asli: jeruk asli untuk vitamin C, buah naga asli untuk antioksidan dan serat, mangga asli untuk vitamin A dan C, teh atau matcha asli untuk antioksidan, kakao asli untuk cokelat.

## Pakem desain

**Susunan dari atas ke bawah:**
1. Logo SunaRi versi sunset (`assets/logo-sunari-sunset.png`), lebar 220 px, mulai di y 250.
2. Judul **SunaRi's *Drinks***: Playfair Display 96 px. "Drinks" italic warna Golden Hour `#FDB15D`.
3. Label produk:
   - Nama: Montserrat Bold, uppercase, satu baris.
   - Deskripsi: Playfair italic.
   - Manfaat: diawali titik emas.
   - Mood: pill berbingkai emas.
4. Garis putus-putus cream, turun tepat ke bibir atau tutup gelas.
5. **SUNARI BEACH RESORT SELAYAR**: Montserrat, spasi lebar, diapit dua garis emas, di y sekitar 1648.

**Keseimbangan:**
- Objek selalu tepat di tengah horizontal frame. Tepi objek diukur dulu, lalu foto di-crop dari file asli.
- Logo, judul, dan label tunggal berada di satu sumbu tengah.
- Label kiri dan kanan sejajar di ketinggian yang sama.
- Tidak ada teks yang menutupi gelas.
- Kalau objek terlalu dekat ke tepi foto, area kosongnya diperpanjang dengan pantulan, lalu diblur dan diberi vignette tipis di kedua sisi.
- Gelas selalu tampil utuh dari bibir sampai dasar. Dasar gelas berada di atas tulisan resort (y ≤ 1620). Kalau perlu, foto diperkecil dan tepinya diperpanjang.
- Mug bergagang: badan mug yang diletakkan di tengah (gagang tidak dihitung), jadi garis putus-putus jatuh di tengah bibir mug. Sisi yang dekat gagang diperpanjang dengan warna tepi, bukan pantulan, supaya gagang tidak muncul dua kali. Background makin blur menjauhi mug, jadi tidak ada garis sambungan (lihat `grade_ice_coffee_milk.py`).

**Grading SunaRi** (`sunari_grade.py`):
- Hitam pekat, tanpa shadow lift.
- Highlight keemasan dan midtone hangat.
- Vibrance untuk warna yang pucat.
- Clarity ditambah, plus sharpening detail.

**Ekspor:**
- Render 2x (2160x3840), lalu diperkecil ke 1080x1920 dengan Lanczos.
- Unsharp mask ringan.
- PNG dengan profil sRGB.

## Cara render ulang

Jalankan dari root repo. Contohnya untuk Coffee Milk:

```bash
python3 social/grade_coffee_milk.py           # grading + crop foto -> bg.jpg
node social/render_story_coffee_milk.js       # render HTML 2x
python3 social/export_story_coffee_milk.py    # ekspor PNG 1080x1920
```

Nama script untuk story lain mengikuti pola `*_tiga_minuman`, `*_coklat_milkshake`, `*_es_teh`, `*_black_coffee`, `*_dragon_fruit`, `*_mango`, dan `*_ice_coffee_milk`. Teks setiap story ada di `story_<nama>.html`.

## Tips upload

- Kirim file ke HP sebagai **dokumen**, bukan foto WhatsApp.
- Di Instagram, aktifkan *Upload at highest quality*. Di TikTok, aktifkan *Allow high-quality uploads*.
- Di TikTok, caption panjang dan tombol di kanan bisa menutupi tulisan resort di bawah. Pakai caption yang pendek.
