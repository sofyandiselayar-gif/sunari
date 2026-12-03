"""Feed 6 Des 2026: "Aktivitas di SunaRi" (5 slide), gaya carousel SunaRi, bahasa pariwisata.
Run: python3 social/build_6des_aktivitas.py && node social/render_ig.js social/aktivitas.html social/aktivitas"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Aktivitas di SunaRi"
S = [full("aktivitas-01", "senja/132-deretan-kelapa-ayunan-dan-matahari-1747.jpg", "50% 30%", F,
          'Pelan&#8209;pelan saja,<br><i>nikmati harinya.</i>', "Ragam aktivitas santai di Pantai Sunari, Selayar.", "Geser →", pw=520)]
A = [("Kano saat senja", 'Mendayung <i>menanti senja.</i>', "Air yang tenang, langit yang mulai jingga. Kano tunggal Rp50.000, kano ganda Rp100.000, paling nyaman mulai pukul 17.00 WITA.",
      "senja/125-memotret-kayak-di-jalur-cahaya-1754.jpg", "50% 68%"),
     ("Snorkeling", 'Mengintip <i>dunia bawah laut.</i>', "Air jernih dan karang yang tenang. Alat snorkeling lengkap dengan pelampung, Rp50.000 per set per hari.",
      "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 45%"),
     ("Ayunan raksasa", 'Berayun <i>di antara kelapa.</i>', "Rasakan angin pantai sambil berayun perlahan. Gratis untuk tamu, tim kami siap membantu.",
      "aktivitas/05-ayunan-raksasa-senja.jpg", "50% 55%"),
     ("Menikmati senja", 'Senja <i>tepat di depan mata.</i>', "Cukup duduk, lalu biarkan langit berganti warna. Di bulan Desember, matahari terbenam sekitar pukul 18.00 sampai 18.15 WITA.",
      "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%"),
     ("Membaca buku", 'Membaca, <i>ditemani angin laut.</i>', "Meja di taman, buku favorit, dan waktu yang berjalan pelan. Tidak ada yang perlu dikejar.",
      "taman/05-meja-taman-view-laut-gazebo.jpg", "50% 55%"),
     ("Berjemur", 'Hangatnya <i>matahari Selayar.</i>', "Rebahan di kursi santai di bawah ketapang, ombak kecil menjadi musik latarnya.",
      "pantai/04-kursi-santai-bawah-pohon.jpg", "50% 60%"),
     ("Bersantai di teras", 'Tanpa jadwal, <i>tanpa buru&#8209;buru.</i>', "Secangkir kopi hangat, laut biru di depan teras. Liburan memang seharusnya sesantai ini.",
      "vip-standard-bungalow/02-teras-view-pantai.jpg", "50% 55%"),
     ("Senja Dinner", 'Makan malam <i>di tepi pantai.</i>', "Ikan bakar dari Bajoy Beach Resto, lampu temaram, dan suara ombak. Pesan sehari sebelumnya.",
      "resto/05-makan-malam-taman.jpg", "50% 55%")]
for n, (k, t, body, src, pos) in enumerate(A, start=2):
    x = framed(f"aktivitas-{n:02d}", src, pos, f"{n:02d} / {N:02d}", k, t, body, F)
    if "snorkeling" in src:
        x = x.replace('style="object-position:50% 50%;"', 'style="object-position:50% 50%;transform:scale(1.9);transform-origin:56% 63%"')
    S.append(x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
              .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S.append(cta("aktivitas-10", "senja/148-afterglow-jingga-lampu-dan-kelapa-1807.jpg", "50% 60%", "Sampai jumpa di Pantai Sunari",
             'Liburan yang tenang <i>menantimu.</i>',
             ["Simpan untuk rencana liburanmu", "Tandai teman yang ingin kamu ajak bersantai"],
             wa_label="Info dan reservasi WA", top=True))
(H / "aktivitas.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
