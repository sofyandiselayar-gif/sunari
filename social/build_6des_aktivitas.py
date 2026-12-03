"""Feed 6 Des 2026: "Aktivitas di SunaRi" (5 slide), gaya carousel SunaRi, bahasa pariwisata.
Run: python3 social/build_6des_aktivitas.py && node social/render_ig.js social/aktivitas.html social/aktivitas"""
import pathlib
from ig_kit import page, full, framed, cta
H = pathlib.Path(__file__).parent
N = 10; F = "Aktivitas di SunaRi"
S = [full("aktivitas-01", "senja/132-deretan-kelapa-ayunan-dan-matahari-1747.jpg", "50% 30%", F,
          'Satu hari,<br><i>banyak cerita.</i>', "Kegiatan seru di Pantai Sunari, Selayar.", "Geser →", pw=520)]
A = [("Kano saat senja", 'Mendayung <i>menuju matahari.</i>', "Kano tunggal Rp50.000 dan kano ganda Rp100.000. Waktu terbaik mulai pukul 17.00 WITA.",
      "senja/125-memotret-kayak-di-jalur-cahaya-1754.jpg", "50% 68%"),
     ("Snorkeling", 'Menyapa <i>taman bawah laut.</i>', "Masker, snorkel, dan fins TUSA. Paket lengkap Rp50.000 per set per hari, termasuk pelampung.",
      "graded/aktivitas__09-rak-alat-snorkeling-coco-bar-1016-feed.jpg", "50% 45%"),
     ("Ayunan raksasa", 'Berayun <i>di antara kelapa.</i>', "Gratis untuk tamu, dibantu tim kami untuk mendapatkan foto terbaik.",
      "aktivitas/05-ayunan-raksasa-senja.jpg", "50% 55%"),
     ("Menikmati senja", 'Senja <i>tepat di depan mata.</i>', "Duduk santai di tepi pantai. Pada bulan Desember, matahari terbenam sekitar pukul 18.00 sampai 18.15 WITA.",
      "senja/127-berdua-di-bawah-payung-matahari-bulat-1755.jpg", "50% 50%"),
     ("Tur Pulau Gusung", 'Terlihat <i>dari Pantai Sunari.</i>', "Snorkeling di Liang Kareta dan Jekneia, lalu menjelajah Gua Balojaha bersama kapten kapal berpengalaman.",
      "pantai/03-pulau-di-seberang.jpg", "50% 62%"),
     ("Tur Pulau Bahuluang", 'Berjalan di atas <i>pasir timbul.</i>', "Snorkeling di Makam Karang, menyusuri pasir timbul saat air surut, dan menjelajah Gua Lipang.",
      "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 55%"),
     ("Polassi dan Tambolongan", 'Mendaki <i>Bukit Nane.</i>', "Pendakian ringan sekitar 15 menit dengan laut di segala arah, lalu snorkeling dan bersantai di pasir timbul Tambolongan.",
      "polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg", "50% 50%"),
     ("Senja Dinner", 'Makan malam <i>di tepi pantai.</i>', "Ikan bakar dan hidangan laut dari Bajoy Beach Resto di taman menghadap laut. Pesan sehari sebelumnya.",
      "resto/05-makan-malam-taman.jpg", "50% 55%")]
for n, (k, t, body, src, pos) in enumerate(A, start=2):
    x = framed(f"aktivitas-{n:02d}", src, pos, f"{n:02d} / {N:02d}", k, t, body, F)
    if "snorkeling" in src:
        x = x.replace('style="object-position:50% 50%;"', 'style="object-position:50% 50%;transform:scale(1.9);transform-origin:56% 63%"')
    S.append(x.replace('<div class="ph">', '<div class="ph" style="height:820px">').replace('top:878px', 'top:940px')
              .replace('top:918px', 'top:980px').replace('top:1086px', 'top:1066px'))
S.append(cta("aktivitas-10", "senja/148-afterglow-jingga-lampu-dan-kelapa-1807.jpg", "50% 60%", "Sampai jumpa di Pantai Sunari",
             'Petualangan seru <i>menantimu.</i>',
             ["Simpan untuk rencana liburanmu", "Tandai teman yang ingin kamu ajak berpetualang"],
             wa_label="Info dan reservasi WA", top=True))
(H / "aktivitas.html").write_text(page(S), encoding="utf-8")
print("ok", len(S))
