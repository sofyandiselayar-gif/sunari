# Voucer Menginap SunaRi

Tiket 210 × 90 mm, tiga tema foto: `kamar` (VIP Standard Bungalow), `superior` (Superior Bungalow) dan `senja`.

| Berkas di `output/` | Kegunaan |
|---|---|
| `voucer-*-kosong.png` | Digital, diisi lewat Canva/HP lalu dikirim via WhatsApp |
| `voucer-*-contoh.png` | Contoh terisi (data fiktif, bukan voucer sah) |
| `voucer-*-A4-isi3.pdf` | Cetak sendiri: 3 tiket per A4, skala 100%, potong di garis putus-putus |
| `voucer-*-cetak-bleed3mm.pdf` | Percetakan: 216 × 96 mm termasuk bleed 3 mm |

Voucer untuk tamu: buat `data-tamu.json`, lalu `node voucer/build.js`. Hasil di `output-tamu/<kunci>/`.
Keduanya sengaja diabaikan git karena repo ini publik (nama tamu + nomor voucer).

```json
{ "nama-berkas": { "tema": "superior", "nama": "...", "tanggal": "Sesuai reservasi", "tipe": "Superior Bungalow",
  "lama": "1 malam", "berlaku": "Selamanya", "pesan": "", "kode": "SUPERIOR", "nomor_awal": 1, "jumlah": 5 } }
```

Nomor voucer = `SNR-<kode tipe kamar>-<urut>`, contoh `SNR-SUPERIOR-0001`.

Satu tamu saja (lebih cepat): `node voucer/build.js <nama-berkas>`.

## Aplikasi voucer digital

Cek dan tandai status voucer: lihat `aplikasi/PANDUAN.md`.
