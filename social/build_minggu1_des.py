"""Batch konten minggu 1 Desember 2026 (lihat RENCANA_DESEMBER_2026.md):
  Jum 4 Des  · Kuis "Pilih Liburan Desembermu"  -> pilih-liburan/   (9 feed + 1 story)
  Sab 5 Des  · "3 Pulau, 1 Hari dari SunaRi"     -> tiga-pulau/      (8 feed + 1 story)
  Min 6 Des  · "Wallpaper Senja Gratis"          -> wallpaper-senja/ (7 feed + 6 story)
Run: python3 social/build_minggu1_des.py && for x in pilih-liburan tiga-pulau wallpaper-senja; do node social/render_ig.js social/$x.html social/$x; done"""
import pathlib
from ig_kit import page, full, framed, cta, question, phone, img, P, LOGO_D
H = pathlib.Path(__file__).parent

# ---------------------------------------------------------------- Jum 4 Des · Kuis liburan
F = "Kuis liburan Desember"
N = 9
A = [full("pilih-01", "graded/senja__72-ayunan-di-antara-kelapa.jpg", "50% 55%",
          "Kuis kecil · 5 pertanyaan", 'Liburan kayak apa sih<br><i>yang kamu banget?</i>',
          "Jawab jujur ya. Catat A, B, atau C di tiap slide.", "Mulai →"),
     question("pilih-02", f"02 / {N:02d}", "Pertanyaan 1 dari 5", 'Ke sini <i>bareng siapa?</i>', [
         ("A", "Berdua aja", "VIP Superior, mandi berendam sambil lihat langit.", "vip-superior-bungalow/06-bathtub-semi-outdoor.jpg", "50% 55%"),
         ("B", "Satu keluarga", "Family Superior, dua lantai, muat sampai 8 orang.", "family-superior-bungalow/01-eksterior-taman.jpg", "50% 55%"),
         ("C", "Sendirian", "Rumah panggung VIP Standard, terasnya langsung ke laut.", "vip-standard-bungalow/04-teras-view-laut.jpg", "50% 55%")], F),
     question("pilih-03", f"03 / {N:02d}", "Pertanyaan 2 dari 5", 'Pagi pertama, <i>kamu ngapain?</i>', [
         ("A", "Bangun subuh", "Lihat nelayan pulang, lautnya masih tenang banget.", "pantai/02-perahu-nelayan-biru.jpg", "50% 60%"),
         ("B", "Ngopi di teras", "Sarapan santai, laut pas di depan mata.", "vip-standard-bungalow/02-teras-view-pantai.jpg", "50% 55%"),
         ("C", "Lanjut tidur", "Nggak ada alarm. Tirainya gelap, kasurnya empuk.", "superior-bungalow/05-kamar-tempat-tidur.jpg", "50% 55%")], F),
     question("pilih-04", f"04 / {N:02d}", "Pertanyaan 3 dari 5", 'Siangnya, <i>maunya ke mana?</i>', [
         ("A", "Nyebrang ke pulau", "Snorkeling, jalan di pasir timbul, balik sebelum senja.", "bahuluang/10-air-dangkal-toska.jpg", "50% 60%"),
         ("B", "Main di pantai", "Pantainya landai, aman buat anak&#8209;anak.", "pantai/05-kursi-santai-dan-kayak.jpg", "50% 60%"),
         ("C", "Nggak ke mana&#8209;mana", "Duduk di taman, baca buku, kena angin laut.", "taman/05-meja-taman-view-laut-gazebo.jpg", "50% 55%")], F),
     question("pilih-05", f"05 / {N:02d}", "Pertanyaan 4 dari 5", 'Matahari <i>mulai turun…</i>', [
         ("A", "Dayung kano", "Single 50&nbsp;ribu, double 100&nbsp;ribu.", "senja/39-kayak-single-samping-1753.jpg", "50% 72%"),
         ("B", "Naik ayunan raksasa", "Gratis, nanti tim kami yang bantu.", "aktivitas/05-ayunan-raksasa-senja.jpg", "50% 60%"),
         ("C", "Duduk di bawah payung", "Pesan es, tunggu lampu gantungnya nyala.", "senja/32-payung-lampu-senja-1751.jpg", "50% 60%")], F),
     question("pilih-06", f"06 / {N:02d}", "Pertanyaan 5 dari 5", 'Makan malamnya <i>apa nih?</i>', [
         ("A", "Bakar&#8209;bakaran", "Ikan, cumi, ayam, langsung dari panggangan Bajoy.", "resto/02-bakar-cumi-ayam.jpg", "50% 50%"),
         ("B", "Senja Dinner", "Meja di taman pinggir laut. Pesan sehari sebelumnya ya.", "resto/05-makan-malam-taman.jpg", "50% 55%"),
         ("C", "Nongkrong di resto", "Lampu bambu, ngobrol sampai lupa jam.", "resto/03-resto-malam.jpg", "50% 50%")], F),
     question("pilih-07", f"07 / {N:02d}", "Hasilnya · hitung jawabanmu", 'Paling banyak <i>A, B, atau C?</i>', [
         ("A", "Si Penjelajah", "Nggak betah diam. Pulau, kano, ikan bakar.", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 55%"),
         ("B", "Si Pencari Tawa", "Yang penting rame&#8209;rame dan semua senang.", "senja/99-keluarga-dan-anak-di-tepi-laut-emas.jpg", "50% 88%"),
         ("C", "Si Pelambat", "Kopi, teras, senja. Udah, itu cukup.", "senja/154-payung-dan-kursi-kosong-menghadap-matahari-1751.jpg", "50% 62%")], F),
     full("pilih-08", "graded/senja__74-matahari-menyentuh-laut-kapal.jpg", "55% 50%", "Apa pun tipemu", 'Ujung&#8209;ujungnya,<br><i>semua nunggu senja.</i>',
          "Awal Desember, mataharinya tenggelam sekitar jam 18.02, pas di depan Pantai Sunari.", f"08 / {N:02d}"),
     cta("pilih-09", "graded/malam__20-gazebo-berlampu-kelapa.jpg", "50% 40%", "Kamu yang mana?",
         'Tulis tipemu di komentar.<br><i>Sisanya biar kami yang siapin.</i>',
         ["<b>Komen</b> A, B, atau C di bawah", "<b>Chat</b> kami di WhatsApp kalau mau langsung diatur", "<b>Tag</b> teman liburanmu"], top=True),
     ]
A_story = [full("story-pilih", "graded/senja__72-ayunan-di-antara-kelapa.jpg", "50% 55%", "Kuis liburan Desember",
                'Kamu tim<br><i>A, B, atau C?</i>', "Coba kuisnya di postingan terbaru kami.", "Lihat feed", story=True)
]
(H / "pilih-liburan.html").write_text(page(A + A_story), encoding="utf-8")

# ---------------------------------------------------------------- Sab 5 Des · 3 pulau
F = "Tur pulau · SunaRi"
inset = f'''<div style="position:absolute;left:100px;top:560px;width:340px;height:240px;border:8px solid #FBF4EC;z-index:2;overflow:hidden">{img("gusung/04-udara-teluk-dan-terumbu.jpg", "50% 50%")}
  <div style="position:absolute;left:0;right:0;bottom:0;background:rgba(40,24,14,.6);color:#FBF4EC;font-weight:600;font-size:16px;letter-spacing:.18em;text-transform:uppercase;padding:7px 12px">Gusung dari udara</div></div>'''
info = f'''<div class="t" id="pulau-07"><div class="ph" style="height:480px">{img("bahuluang/13-berdiri-di-air-dangkal.jpg", "50% 45%")}</div><div class="pg">07 / 08</div>
  <div class="kick" style="top:600px">Sudah disiapkan</div><div class="ttl" style="top:640px">Kamu cukup <i>membawa diri.</i></div>
  <ul class="chk" style="top:740px">{"".join(f'<li><span class="dot"></span>{x}</li>' for x in ["Kapal sewa privat", "Perlengkapan snorkeling &amp; pelampung", "Lunchbox &amp; air mineral", "Tiket masuk semua destinasi", "Kapten &amp; kru berpengalaman"])}</ul>
  <div class="body" style="top:1112px;font-size:24px;color:#7A5039">Pasir timbul tergantung pasang-surut. Demi keselamatan, rute dapat disesuaikan dengan cuaca.</div>
  <div class="bt"><span><span class="dot"></span>{F}</span><span>Geser →</span></div></div>'''
B = [full("pulau-01", "bahuluang/11-berjalan-ke-laut-dan-kapal.jpg", "38% 50%", "Tur pulau · Selayar", '3 pulau yang bisa kamu jelajahi <i>dalam sehari.</i>',
          "Pagi berangkat dari SunaRi, sore kembali tepat untuk senja.", pw=380),
     framed("pulau-02", "bahuluang/05-kapal-menuju-pulau.jpg", "50% 62%", "02 / 08", "Cara kerjanya", 'Pagi di pulau, <i>senja di Pantai Sunari.</i>',
            "Kapal, alat snorkeling, dan lunchbox sudah disiapkan. Kamu tinggal menikmati.", F),
     framed("pulau-03", "senja/51-kayak-double-jalur-cahaya-1751.jpg", "50% 38%", "03 / 08", "01 · Pulau Gusung", 'Pulau yang kamu lihat <i>setiap senja.</i>',
            "Kapal berangkat dari depan resort. Snorkeling di Liang Kareta &amp; Jekneia, lalu jelajah Gua Balojaha.", F, extra=inset),
     framed("pulau-04", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 55%", "04 / 08", "02 · Pulau Bahuluang", 'Berjalan di atas <i>pasir timbul.</i>',
            "Snorkeling di Makam Karang, lalu menyusuri Pasir Timbul saat air surut, sebelum makan siang di pantai.", F),
     framed("pulau-05", "bahuluang/06-gua-lipang-stalaktit.jpg", "50% 45%", "05 / 08", "02 · Pulau Bahuluang", 'Masuk ke dalam <i>Gua Lipang.</i>',
            "Stalaktit menjuntai dan lorong batu yang sejuk, petualangan kecil sebelum perjalanan pulang.", F),
     framed("pulau-06", "polassi-tambolongan/07-punggung-bukit-nane-dan-teluk.jpg", "50% 50%", "06 / 08", "03 · Polassi &amp; Tambolongan",
            '15 menit mendaki, <i>laut di segala arah.</i>', "Trekking Bukit Nane, lalu snorkeling di Tambolongan dan bersantai di pasir timbulnya.", F),
     info,
     cta("pulau-08", "senja/41-kayak-single-belakang-b-1753.jpg", "50% 45%", "Tur pulau dari SunaRi", 'Pagi menjelajah,<br><i>sore pulang ke senja.</i>',
         ["<b>Simpan</b> untuk rencana liburanmu", "<b>Tag</b> teman yang suka petualangan"], wa_label="Tanya jadwal tur · WA", top=True),
     ]
B_story = [full("story-pulau", "bahuluang/12-berjalan-di-pasir-timbul.jpg", "50% 50%", "Tur pulau · Selayar",
                '3 pulau, 1 hari. <i>Kamu pilih yang mana?</i>', "Gusung · Bahuluang · Polassi &amp; Tambolongan. Lihat feed terbaru.", "Lihat feed", story=True)
]
(H / "tiga-pulau.html").write_text(page(B + B_story), encoding="utf-8")

# ---------------------------------------------------------------- Min 6 Des · Wallpaper
WP = [("senja/65-kayak-single-matahari-terbenam-1753.jpg", "50% 50%", "Kano di ujung hari"),
      ("aktivitas/06-ayunan-gaun-merah-senja.jpg", "50% 50%", "Ayunan &amp; langit jingga"),
      ("senja/68-kayak-pelampung-jalur-cahaya-1748.jpg", "50% 50%", "Jalur cahaya"),
      ("senja/52-pohon-kelapa-bungalow-1747.jpg", "50% 50%", "Kelapa &amp; matahari"),
      ("senja/60-berdua-bawah-payung-kelapa-1753.jpg", "50% 50%", "Berdua di bawah payung")]
C = [f'''<div class="t" id="wallpaper-01"><div class="kick" style="top:80px">Gratis dari Pantai Sunari</div>
  <div class="ttl" style="top:120px;font-size:72px">5 wallpaper senja <i>untuk layar HP-mu.</i></div>
  {phone(WP[1][0], WP[1][1], 70, 440, 700, z=1)}{phone(WP[2][0], WP[2][1], 687, 440, 700, z=1)}{phone(WP[0][0], WP[0][1], 334, 360, 860, z=2)}
  <div class="bt"><span><span class="dot"></span>Simpan &amp; pasang</span><span>Pilih favoritmu →</span></div></div>''']
for n, (src, pos, name) in enumerate(WP, start=1):
    C.append(f'''<div class="t" id="wallpaper-{n + 1:02d}">{phone(src, pos, 327, 64, 900, z=2)}
  <div class="kick" style="top:1018px">Wallpaper {n:02d} / 05</div><div class="ttl" style="top:1056px;font-size:58px">{name}</div>
  <div class="body" style="top:1136px;font-size:26px">Versi layar penuh ada di story kami hari ini.</div>
  <div class="bt"><span><span class="dot"></span>Wallpaper senja · SunaRi</span><span>{"Geser →" if n < 5 else "Satu lagi →"}</span></div></div>''')
C.append(cta("wallpaper-07", "graded/senja__56-drone-kelapa-payung-1749.jpg", "50% 50%", "Wallpaper senja",
             'Pasang yang mana?<br><i>Tulis nomornya di komentar.</i>',
             ["<b>Simpan</b> postingan ini", "<b>Bagikan</b> ke teman yang butuh senja di layarnya"],
             note="Kalau suatu hari ingin melihatnya langsung, senja ini menunggumu di Pantai Sunari.", top=True))
C_story = [f'''<div class="t s" id="story-wallpaper-00">{img(WP[1][0], WP[1][1], "bg")}<div class="sh"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="fk" style="top:440px">Gratis untukmu</div><div class="fh" style="top:484px">5 wallpaper senja.<br><i>Pilih, lalu pasang.</i></div>
  <div class="card" style="bottom:330px"><ul style="margin-top:0;border-top:none">
    <li><span class="dot"></span><span><b>Tahan layar</b> agar tampilan story bersih</span></li>
    <li><span class="dot"></span><span><b>Screenshot</b>, lalu jadikan wallpaper</span></li>
    <li style="border-bottom:none"><span class="dot"></span><span>Geser untuk melihat kelima wallpaper</span></li></ul></div></div>''']
for n, (src, pos, name) in enumerate(WP, start=1):
    C_story.append(f'''<div class="t s" id="story-wallpaper-{n:02d}">{img(src, pos, "bg")}<div class="wm">SunaRi · Pantai Sunari, Selayar</div></div>''')
(H / "wallpaper-senja.html").write_text(page(C + C_story), encoding="utf-8")
print("ok", len(A) + len(A_story), len(B) + len(B_story), len(C) + len(C_story))
