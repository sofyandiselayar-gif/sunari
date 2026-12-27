# Voucer Menginap SunaRi

Tiket 210 × 90 mm, dua tema foto: `kamar` (VIP Standard Bungalow) dan `senja`.

| Berkas di `output/` | Kegunaan |
|---|---|
| `voucer-*-kosong.png` | Digital, diisi lewat Canva/HP lalu dikirim via WhatsApp |
| `voucer-*-contoh.png` | Contoh terisi (data fiktif, bukan voucer sah) |
| `voucer-*-A4-isi3.pdf` | Cetak sendiri: 3 tiket per A4, skala 100%, potong di garis putus-putus |
| `voucer-*-cetak-bleed3mm.pdf` | Percetakan: 216 × 96 mm termasuk bleed 3 mm |

Voucer terisi: tambah entri di `data.json` (kunci = nama berkas), lalu `node voucer/build.js`.
