# Aplikasi Voucer Digital SunaRi

Halaman web untuk tamu dan admin. Data tersimpan di Google Sheets milik SunaRi. Gratis, tamu tidak perlu akun.

## Pasang (sekali saja, bisa dari HP)

Siapkan kode sekali tempel: `node voucer/aplikasi/satu-berkas.js`. Hasilnya di `voucer/output-tamu/aplikasi/`:
`salin-kode.html` (tombol salin + langkah) dan `Kode-satu-berkas.gs.txt`.

1. Buka <https://script.google.com/home/projects/create> dengan akun Google SunaRi, tempel kodenya, simpan.
2. Jalankan fungsi **mulai**, beri izin. Log menampilkan **PIN Admin** dan alamat Sheet "Voucer SunaRi" yang dibuat otomatis.
3. **Terapkan > Penerapan baru > Aplikasi web**. Jalankan sebagai: **Saya**. Akses: **Siapa saja**. Salin tautan `/exec`.

Coba dulu lewat tab samaran sebelum dibagikan.

## Pakai sehari-hari

- **Kirim ke tamu:** masuk sebagai admin > **Pesan WhatsApp** pada voucer tamu > **Salin pesan**.
- **Saat check-in:** admin menekan **Tandai terpakai**. Salah tekan? Admin bisa **Batalkan**. Tamu hanya bisa melihat status.
- **Voucer baru:** **Tambah voucer**. Nomor lanjut otomatis per tipe kamar.

## Keamanan

- Jangan bagikan Google Sheet-nya: isinya semua PIN.
- Salah PIN 5 kali: terkunci 15 menit.
- PIN Admin bisa diganti di tab Pengaturan, minimal 8 karakter.

## Mengubah kode

Setelah mengubah kode: **Terapkan > Kelola penerapan** > pensil > Versi: **Versi baru**. Tautannya tetap sama.
Uji: `node voucer/aplikasi/tes.js` (juga memperbarui `demo.html`).

## Versi di Claude (khusus staf)

`claude.html` dijalankan sebagai artifact Claude: hanya pemilik dan Editor yang bisa membuka datanya. Uji: `node voucer/aplikasi/tes-claude.js`.
Tamu tanpa akun tetap memerlukan versi Google di atas. Pakai salah satu saja, datanya tidak tersambung.

PDF di versi Claude dibuat oleh `pdf.js` (aset di `pdf/`, disiapkan `siapkan-aset-pdf.js`).
