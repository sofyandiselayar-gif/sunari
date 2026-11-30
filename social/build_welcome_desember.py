"""Carousel "Welcome Desember" (10 slide, 1080x1350), gaya carousel SunaRi (seperti "Senja Hari Ini"):
hook foto penuh + 8 slide "cara menikmati Desember di SunaRi" + penutup CTA. Mengikuti social/ATURAN_CAROUSEL.md.
Run: python3 social/build_welcome_desember.py && node social/render_welcome_desember.js -> social/welcome-desember/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"

# --- color grading look SunaRi (fungsi dari grade_senja_cerita.py, resolusi lebih besar untuk render 2x) ---
src = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0]
src = src.replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
ns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(src, ns)
TO_GRADE = {"senja/63-kayak-single-jalur-cahaya-1748.jpg": .45, "senja/67-matahari-setengah-kayak-b-1754.jpg": .45,
            "senja/62-dua-kayak-memotret-1748.jpg": .45, "senja/61-berdua-bawah-payung-dekat-1753.jpg": .4,
            "senja/01-siluet-tamu-di-air.jpg": .4, "senja/43-teras-bingkai-daun-b-1743.jpg": .45, "taman/05-meja-taman-view-laut-gazebo.jpg": .8}
for f, s_ in TO_GRADE.items(): ns["grade"](f, s_)
msrc = (H / "grade_malam.py").read_text().split("JOBS")[0].replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
mns = {"__file__": str(H / "grade_malam.py")}; exec(msrc, mns)
for f in ["17-tepi-pantai-lampu-gantung.jpg", "11-teras-samping-bungalow-lampu.jpg"]: mns["grade"](f, .9)

LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita.py").read_text().split('CSS = """')[1].split('"""')[0]

# (foto, posisi, kicker, judul, keterangan)
SL = [("senja__67-matahari-setengah-kayak-b-1754.jpg", "50% 80%", "Jam senja Desember", 'Pukul <em>18.01–18.15</em>',
       "Matahari terbenam tepat di depan Pantai Sunari, setiap sore sepanjang bulan. Datanglah 30 menit lebih awal."),
      ("senja__62-dua-kayak-memotret-1748.jpg", "50% 68%", "01 · Mendayung", 'Memotret dari <em>tengah laut</em>',
       "Dayung pelan ke jalur cahaya, lalu abadikan senjanya. Kayak bisa disewa di tepi pantai."),
      ("senja__61-berdua-bawah-payung-dekat-1753.jpg", "50% 58%", "02 · Berdua", 'Satu payung, <em>dua cerita</em>',
       "Matahari turun tepat di bawah payung. Obrolan pelan, minuman dingin, laut di depan mata."),
      ("senja__01-siluet-tamu-di-air.jpg", "50% 50%", "03 · Bermain air", 'Kaki di air, <em>mata ke senja</em>',
       "Laut sore yang hangat dan tenang, kayak di sisi, matahari tepat di depan."),
      ("senja__43-teras-bingkai-daun-b-1743.jpg", "50% 30%", "04 · Dari kamar", 'Senja dari <em>teras</em>',
       "Matahari terlihat dari sela daun, tanpa perlu beranjak dari teras bungalow."),
      ("malam__17-tepi-pantai-lampu-gantung.jpg", "50% 60%", "05 · Makan malam", 'Meja di tepi <em>pantai</em>',
       "Lampu gantung menyala, suara ombak menemani makan malam dari Bajoy Beach Resto."),
      ("malam__11-teras-samping-bungalow-lampu.jpg", "40% 55%", "06 · Malam", 'Teras yang <em>tenang</em>',
       "Lampu teras menyala, angin laut masuk pelan. Malam di Selayar tidak perlu terburu-buru."),
      ("senja__05-meja-taman-view-laut-gazebo.jpg", "50% 60%", "07 · Pagi", 'Kopi di <em>taman</em>',
       "Meja kayu, bunga kamboja, laut biru di ujung taman. Awal hari yang pelan."),
      ]
N = len(SL) + 2
T = [f'''<div class="t fc" id="wd-01"><img class="bgf" src="{G}senja__63-kayak-single-jalur-cahaya-1748.jpg" style="object-position:50% 72%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Halo Desember · Pantai Sunari</div>
  <div class="fh">Desember sudah <em>datang.</em><br>Mau ke mana?</div>
  <div class="tm"><b>18.01</b><span>WITA · 1 DES</span></div>
  <div class="fg">Geser, kami punya ide &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''']
for k, (img, pos, kick, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="wd-{k:02d}"><div class="ph"><img src="{G}{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">{kick}</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">{TAG}</span><span>{k:02d} / {N:02d}</span></div></div>''')
TIPS = ["Simpan untuk rencana libur akhir tahun", "Tag orang yang mau kamu ajak", "31 Des: senja terakhir 2026, pukul 18.15", "Tanya kamar & jemputan lewat WhatsApp"]
T.append(f'''<div class="t" id="wd-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:360px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:420px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Tutup tahun di tepi pantai</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.1;margin-top:14px">Senja ini <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:40px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:20px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">{TAG}</div></div>''')
(H / "welcome_desember.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
