# Countdown by the Sea 2027 – Sunari Beach Resort, Selayar

New Year's Eve · 31 Des 2026 · 20.00 WITA – selesai
Paket: **Rp 120.000 / orang** · DP 50%
WhatsApp reservasi: 0821-8903-3044 (wa.me/6282189033044)

## Isi folder

| Path | Isi |
|---|---|
| `index.html` | Generator tiket. Data reservasi ada di array `BOOKINGS`. |
| `tiket/` | Tiket PNG per tamu (`Tiket-SNR-NYE-XXXX-Nama.png`). |
| `foto/` | Foto sunset untuk tiket (bergantian otomatis). |
| `qrcode.js` | Library QR (MIT). QR di tiket membuka WhatsApp berisi detail booking. |
| `story/` | Story Instagram 1080×1920 PNG: pengumuman + countdown harian 17–31 Des. |
| `Story-NYE-2027-Sunari.zip` | Semua PNG story dalam satu ZIP (tanpa kompresi). |

## Cara menambah reservasi

1. Buka `index.html`, tambahkan baris baru di **bawah** array `BOOKINGS`:
   `{ name: 'Nama Tamu', pax: 2, payment: 'DP 50%' },`
   - `payment` boleh `'DP 50%'`, `'Lunas'`, `'Bayar di lokasi'`, atau `''` (kosong = baris Status disembunyikan).
2. Kode booking (SNR-NYE-0001, 0002, …), warna tiket (emas/biru), dan foto dibuat otomatis berurutan.
   **Jangan menghapus atau menyisipkan baris di tengah**: kode tiket yang sudah dikirim akan bergeser.
3. Render ulang PNG dengan Playwright (viewport 420 px, deviceScaleFactor 3), screenshot setiap elemen `.ticket`
   ke `tiket/Tiket-<kode>-<nama>.png`. Output hanya PNG.
4. Cek QR dengan pemindai (mis. `zxing-cpp`) sebelum dikirim.

## Daftar reservasi (per 24 Des 2026)

Jek (0001) dan Ikal (0002) tidak dimasukkan ke daftar tagihan; kodenya tetap tidak dipakai ulang.

| Kode | Nama | Org | Total | DP | Sisa |
|---|---|---|---|---|---|
| SNR-NYE-0003 | Yuli | 2 | 240.000 | ✅ 120.000 | 120.000 |
| SNR-NYE-0004 | Selayar Dive Adventure | 15 | 1.800.000 | belum | 1.800.000 |
| SNR-NYE-0005 | Diah | 3 | 360.000 | ✅ 180.000 | 180.000 |
| SNR-NYE-0006 | Diah-02 | 1 | 120.000 | bayar di lokasi | 120.000 |
| SNR-NYE-0007 | Sri Ayu Widyasari | 4 | 480.000 | ✅ 240.000 | 240.000 |
| SNR-NYE-0008 | Sri Wahyuni | 2 | 240.000 | belum | 240.000 |
| **Total** | 6 reservasi | **27** | **3.240.000** | **540.000** | **2.700.000** |
