# Paket Dinner · Menu Komplit

Story 3 frame 1080×1920 di `social/paket-dinner/` (`paket-dinner-1.jpg` s.d. `-3.jpg`).
Tema makan malam: latar gelap hangat, teks krem, aksen Golden Hour, kolase foto melengkung (mengikuti referensi), foto di-grading hangat.
Ubah harga/menu di bagian CONTENT `social/build_paket_dinner.py`, lalu:
```
python3 social/build_paket_dinner.py && node social/render_paket_dinner.js && python3 social/export_paket_dinner.py
```

| Frame | Isi | Kalimat |
|---|---|---|
| 1 | Sampul: kolase 5 foto (ikan sambal, udang, prasmanan, sate, tahu-tempe) | *Satu meja, banyak tawa.* Makan malam prasmanan untuk kantor, arisan, dan keluarga. |
| 2 | Menu + harga, 3 foto (ikan bakar, ikan bakar & nasi, cah kangkung) | *Hangat dari dapur, langsung ke meja.* · *Makan bersama, pulang membawa cerita.* |
| 3 | Fasilitas, syarat, ajakan | *Kamu cukup datang, sisanya biar kami.* · *Ceritakan rencana acaramu, kami bantu siapkan.* |

Foto tidak berulang dalam satu seri. Foto 09 & 11 berisi wajah tamu: yang dipakai hanya potongan meja (tanpa wajah).

## Versi 1 gambar (Full HD)
Semua isi digabung dalam satu gambar 1080×1920: `social/paket-dinner/SunaRi_Paket_Dinner_FullHD.png` dan `.jpg` (q98).
Dirender 2× (2160×3840) lalu diperkecil ke Full HD agar teks & foto tajam.
```
python3 social/build_paket_dinner_poster.py && node social/render_paket_dinner_poster.js && python3 social/export_paket_dinner_poster.py
```

## Stiker tautan (frame 3)
Teks stiker: **Rencanakan acaramu**
```
https://wa.me/6282189033044?text=Halo%20SunaRi%2C%20saya%20tertarik%20Paket%20Dinner%20Menu%20Komplit.%0ATanggal%20acara%3A%20%0AJumlah%20orang%3A%20%0AJam%20kedatangan%3A%20%0ANama%20acara%3A%20
```

## Caption Instagram
> 🍽️ Satu meja, banyak tawa.
> Ada rencana kumpul kantor, arisan, atau makan malam keluarga? Biar kami yang siapkan hidangannya, kamu cukup datang dan menikmati obrolan.
>
> **Menu Komplit (prasmanan) · Rp150.000/orang**
> Ikan bakar, udang krispi, sate ayam, cah kangkung, tahu & tempe, nasi putih, air mineral, dan buah segar.
>
> Sudah termasuk pajak 10%, tiket masuk area & parkir gratis. Pelayanan hingga 21.00 WITA.
> Minimal 20 orang, pesan paling lambat H-1.
>
> Ceritakan rencana acaramu lewat WhatsApp 0821-8903-3044, kami bantu siapkan. 🌴
>
> #SunaRiSelayar #sunarisunsetmoment #Selayar #KulinerSelayar #GatheringSelayar

## Pesan WhatsApp (broadcast / balasan cepat)
> Halo Kak 😊 Untuk acara kantor, arisan, atau kumpul keluarga, SunaRi punya *Paket Dinner Menu Komplit* (prasmanan, ruang indoor).
> Rp150.000/orang sudah termasuk pajak 10%, tiket masuk area & parkir gratis.
> Menu: ikan bakar, udang krispi, sate ayam, cah kangkung, tahu & tempe, nasi putih, air mineral, buah segar.
> Minimal 20 orang, pesan paling lambat H-1, pelayanan hingga 21.00 WITA.
> Boleh ceritakan tanggal dan jumlah tamunya, nanti kami bantu siapkan.
