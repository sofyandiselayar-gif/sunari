# Panduan Go-Live Website SunaRi

Domain: **sunaribeachresortselayar.com** (dibeli di **Hostinger**, domain saja tanpa paket hosting)
Hosting: **Cloudflare Pages** (gratis, HTTPS otomatis, server di Jakarta)
Sumber file: folder `website/` di repo GitHub `sofyandiselayar-gif/sunari`

Urutan kerja: **A → B → C → D → E**. Total waktu kerja ±1 jam. Setelah itu tinggal menunggu
pergantian nameserver aktif, biasanya kurang dari 2 jam, paling lama 24 jam.

> Tampilan menu di Cloudflare dan di panel registrar bisa sedikit berbeda dari yang tertulis di sini.
> Cari menu dengan nama yang mirip.

---

## A. Beli domain di registrar lokal

Contoh registrar: Niagahoster, Rumahweb, DomaiNesia, IDCloudHost, Jagoan Hosting.

1. Cari **sunaribeachresortselayar.com** di halaman cek domain, lalu pastikan statusnya *tersedia*.
2. Beli **domain .com saja**. Kalau sanggup, ambil 2–3 tahun sekaligus supaya tidak lupa perpanjang.
3. **Tolak semua tambahan** berikut:
   - **Hosting**: website ditaruh gratis di Cloudflare.
   - **SSL berbayar**: Cloudflare memberi HTTPS gratis.
   - **Email hosting**: bisa diganti Email Routing gratis, lihat bagian F.
   - **Website builder**: tidak dibutuhkan.

   Kalau **perlindungan privasi WHOIS** (ID Protection) ditawarkan gratis, aktifkan.
4. Isi data pemilik domain dengan **nama pemilik/badan usaha resort** dan **email yang dipegang
   pemilik sendiri**, bukan email staf atau pembuat website. Siapa pun yang memegang email ini
   memegang domainnya.
5. Selesaikan pembayaran, lalu konfirmasi email verifikasi dari registrar. Untuk domain .com,
   email verifikasi ini wajib diklik dalam 15 hari. Kalau tidak, domain akan dibekukan.
6. Catat tanggal kedaluwarsa domain, lalu aktifkan **perpanjangan otomatis** kalau ada.
7. Kalau ada menu **DNSSEC**, biarkan dalam keadaan **mati** untuk sekarang.

### Di Hostinger (hPanel)
- Beli lewat **hostinger.co.id → Domain**. Di keranjang, hapus paket hosting atau email yang ikut
  ditawarkan. **Domain privacy protection** yang gratis biarkan aktif.
- Setelah membayar, buka **hPanel → Domains → sunaribeachresortselayar.com**. Lengkapi data
  pemilik jika diminta, lalu klik tautan di email verifikasi dari Hostinger.
- Di halaman domain yang sama, pastikan **Auto-renewal** aktif dan **Domain lock** menyala.
- Jangan pasang website builder atau "Connect website" di Hostinger. Website ada di Cloudflare.

## B. Buat akun Cloudflare dan hubungkan GitHub

1. Daftar di **dash.cloudflare.com** memakai email pemilik, lalu aktifkan **verifikasi dua langkah (2FA)**.
2. Buka **Workers & Pages → Create → Pages → Connect to Git**.
3. Izinkan Cloudflare mengakses GitHub, lalu pilih repo **sunari**.
4. Isi pengaturan build seperti ini:

   | Pengaturan | Isi |
   |---|---|
   | Project name | `sunari` (alamat sementara menjadi `sunari.pages.dev`) |
   | Production branch | branch utama repo (lihat catatan di bawah) |
   | Framework preset | **None** |
   | Build command | *(kosongkan)* |
   | Build output directory | **`website`** |

5. Klik **Save and Deploy**, lalu buka alamat `….pages.dev` dan pastikan website tampil lengkap.

**Catatan branch:** Cloudflare otomatis memperbarui website setiap kali branch produksi berubah.
Semua pekerjaan website ada di branch `ccr-1677a757-xdqfym`. Gabungkan dulu branch itu ke branch
utama repo lewat pull request, lalu pilih branch utama itu sebagai *Production branch*.

## C. Pindahkan DNS domain ke Cloudflare

1. Di Cloudflare, buka **Add a domain** (atau *Add site*), isi `sunaribeachresortselayar.com`,
   lalu pilih paket **Free**.
2. Cloudflare memberi **dua nameserver**, misalnya `xxx.ns.cloudflare.com` dan `yyy.ns.cloudflare.com`.
3. Di **hPanel → Domains → sunaribeachresortselayar.com → DNS / Nameservers**:
   - Pastikan **DNSSEC** mati.
   - Klik **Change nameservers** (Ubah nameserver), lalu pilih *Change nameservers* atau
     *gunakan nameserver kustom*.
   - Isi **Nameserver 1** dan **Nameserver 2** dengan dua nameserver dari Cloudflare, lalu hapus
     isian lain kalau ada.
   - Simpan. Kalau Hostinger memperingatkan bahwa domain tidak lagi memakai DNS Hostinger, setujui.
4. Tunggu email dari Cloudflare yang menyatakan domain sudah **Active**.

## D. Sambungkan domain ke website

1. Buka **Workers & Pages → sunari → Custom domains → Set up a custom domain**.
2. Tambahkan `sunaribeachresortselayar.com`, lalu tambahkan juga `www.sunaribeachresortselayar.com`.
   Cloudflare otomatis membuat catatan DNS dan sertifikat HTTPS.
3. Buka **Rules → Redirect Rules → Create rule** dan pilih template **"Redirect from WWW to root"**.
   Dengan begitu semua alamat `www.` diarahkan ke alamat utama tanpa `www`, sama dengan alamat
   canonical di website.
4. Buka **SSL/TLS → Edge Certificates** dan aktifkan **Always Use HTTPS**.

## E. Cek setelah online

- [ ] `https://sunaribeachresortselayar.com` terbuka dengan ikon gembok, di HP dan laptop.
- [ ] `http://…` dan `www.…` otomatis pindah ke `https://sunaribeachresortselayar.com`.
- [ ] Menu Kamar, Pengalaman, Bajoy, Lokasi, Tentang, dan Kebijakan terbuka. Alamatnya tanpa `.html`, misalnya `/kamar`.
- [ ] Tombol ID/EN berfungsi, dan pilihan bahasa tetap tersimpan saat pindah halaman.
- [ ] Formulir reservasi membuka WhatsApp dengan pesan terisi ke nomor 0821-8903-3044.
- [ ] Peta Google Maps tampil di halaman Lokasi.
- [ ] Kirim tautan website lewat WhatsApp ke nomor sendiri. Gambar pratinjau dan logo harus muncul.
- [ ] Alamat yang tidak ada (misalnya `/coba`) menampilkan halaman 404 SunaRi.
- [ ] `https://sunaribeachresortselayar.com/sitemap.xml` dan `/robots.txt` bisa dibuka.

## F. (Opsional) Email @sunaribeachresortselayar.com gratis

Buka **Email → Email Routing** di Cloudflare. Buat alamat seperti `reservasi@sunaribeachresortselayar.com`
dan teruskan ke Gmail pemilik. Email yang masuk ke alamat itu langsung tiba di Gmail.
Untuk membalas *dari* alamat ini, perlu pengaturan tambahan atau layanan email berbayar.

---

## Setelah online (tahap 8)

- Daftarkan website di **Google Search Console**. Verifikasi lewat DNS sangat mudah karena domain
  sudah di Cloudflare. Setelah itu kirim `sitemap.xml`.
- Isi kolom website di **Google Business Profile**, **WhatsApp Business**, **bio Instagram**, dan profil OTA.
- Pasang statistik pengunjung, misalnya Cloudflare Web Analytics (gratis, tanpa cookie) atau Google Analytics.

## Memperbarui website

1. Ubah data di `website/rooms_data.py` atau `website/content_data.py`, atau ubah langsung `website/index.html`.
2. Dari folder `website/`, jalankan `python3 build_pages.py`. Kalau ada foto baru, jalankan
   `python3 build_images.py` terlebih dahulu.
3. Cek hasilnya di komputer dengan `python3 preview.py`, lalu buka `http://localhost:8000`.
4. Commit dan push ke branch produksi. Cloudflare otomatis memperbarui website dalam 1–2 menit.
