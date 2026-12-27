# Aplikasi Voucer Digital SunaRi

Halaman web untuk tamu dan admin. Data tersimpan di Google Sheets milik SunaRi. Gratis, tamu tidak perlu akun.

## Pasang (sekali saja, sekitar 10 menit, pakai komputer)

1. Buka <https://sheets.new> dengan akun Google SunaRi. Beri nama **Voucer SunaRi**.
2. Menu **Ekstensi > Apps Script**.
3. Di berkas `Code.gs`, hapus isinya, lalu tempel seluruh isi `Code.gs.txt`.
4. Klik **+** di samping "File" > **HTML**, beri nama `Index` (tanpa .html). Hapus isinya, lalu tempel seluruh isi `Index.html.txt`.
5. Klik **Simpan**. Di atas, pilih fungsi **siapkan**, lalu **Jalankan**. Google meminta izin: pilih akun Anda > **Lanjutan** > **Buka (tidak aman)** > **Izinkan**. Peringatan ini muncul karena aplikasinya buatan sendiri.
6. Kembali ke Sheet. Tab **Voucer** berisi daftar voucer dan PIN tamu, tab **Pengaturan** berisi **PIN Admin**.
7. Di Apps Script: **Terapkan > Penerapan baru** > ikon roda gigi > **Aplikasi web**.
   - Jalankan sebagai: **Saya**
   - Yang memiliki akses: **Siapa saja** (bukan "Siapa saja yang memiliki akun Google")
8. Klik **Terapkan**, lalu salin tautan yang berakhiran `/exec`. Itulah alamat aplikasinya.

Coba dulu lewat jendela penyamaran (incognito) sebelum dibagikan.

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
