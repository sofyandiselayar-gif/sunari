# Instruksi untuk Claude di repo SunaRi

## Humanizer wajib di setiap output

Jalankan skill `humanizer` (`.claude/skills/humanizer`) pada setiap teks yang dihasilkan, sebelum diserahkan ke pengguna. Ini berlaku untuk:

- teks di dalam desain: feed, story, carousel, highlight, katalog WhatsApp, materi cetak
- caption, bio, deskripsi OTA, template pesan WhatsApp, ebook, dan dokumen markdown
- balasan chat ke pengguna, pesan commit, dan deskripsi PR

Kalau teks ada di dalam gambar, jalankan humanizer dulu, baru render.

Yang tidak diubah: tagline brand "Tempat senja *pulang.*", nama tempat, nomor WA, harga, dan fakta lain dari pengguna.
