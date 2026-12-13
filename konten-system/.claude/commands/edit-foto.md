---
description: Edit foto massal (warna, crop feed/story, logo)
---

Edit foto di folder: $ARGUMENTS

1. Lihat beberapa foto untuk menentukan preset: pantai, interior, sunset, atau natural.
   Jika foto campuran, kelompokkan per preset. Warna kulit tidak boleh oranye;
   jika ada orang, mulai dari preset natural.
2. Jalankan:
   python scripts/edit_foto.py <folder> output/<tanggal>-edit --preset <preset> --format semua [--logo ../assets/logo-sunari-color-dark.png]
   (logo hanya untuk foto lepasan; untuk carousel/story edit TANPA --logo)
3. Buka 2–3 hasil, bandingkan dengan aslinya. Jika terlalu jenuh/hangat,
   jalankan ulang dengan --kekuatan 0.6 (default 1.0).
4. Laporkan jumlah foto dan lokasi hasil.
