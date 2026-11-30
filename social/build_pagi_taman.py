"""Carousel "Pagi di Taman SunaRi" (7 slide, 1080x1350), gaya carousel SunaRi (seperti "Senja Hari Ini"):
hook foto penuh + 5 slide foto taman (belum pernah dipakai) + penutup CTA. Mengikuti social/ATURAN_CAROUSEL.md.
Run: python3 social/build_pagi_taman.py && node social/render_pagi_taman.js -> social/pagi-taman/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"

# --- color grading look SunaRi (fungsi dari grade_senja_cerita.py, resolusi lebih besar untuk render 2x) ---
src = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0]
src = src.replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
ns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(src, ns)
PH = ["02-bungalow-bougainvillea.jpg", "03-taman-dari-teras-bungalow.jpg", "06-jalan-setapak-kamboja.jpg", "08-meja-taman-kamboja-a.jpg",
      "10-meja-taman-a-frame-langit.jpg", "11-meja-taman-dahan-kamboja.jpg"]   # 02: cap tanggal di bawah dipotong lewat crop
for f in PH: ns["grade"]("taman/" + f, .55)   # -> graded/senja__<nama> (look SunaRi)

LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita.py").read_text().split('CSS = """')[1].split('"""')[0]
SL = [("03-taman-dari-teras-bungalow.jpg", "50% 30%", "Dari teras", 'Buka pintu, <em>taman menyapa</em>',
       "Jalan batu dan bougenvil di depan mata. Pagi dimulai dari tangga teras bungalow."),
      ("06-jalan-setapak-kamboja.jpg", "50% 55%", "Jalan pagi", 'Setapak di bawah <em>kamboja</em>',
       "Berjalan pelan di antara pohon kamboja dan kelapa, tanpa tujuan, tanpa jam."),
      ("08-meja-taman-kamboja-a.jpg", "50% 62%", "Sarapan", 'Kopi di <em>meja taman</em>',
       "Sarapan sudah termasuk di setiap kamar. Setelahnya, bawa kopimu ke meja di bawah bunga."),
      ("10-meja-taman-a-frame-langit.jpg", "50% 0%;transform:scale(1.5);transform-origin:25% 0%", "Di balik bunga", 'Atap A-frame, <em>langit cerah</em>',
       "Bungalow kayu bersembunyi di balik taman. Pagi di Selayar selalu terasa lebih panjang."),
      ("11-meja-taman-dahan-kamboja.jpg", "50% 0%;transform:scale(1.45);transform-origin:35% 0%", "Teduh", 'Di bawah <em>dahan kamboja</em>',
       "Angin laut, bayangan daun, dan buku yang akhirnya selesai dibaca.")]
N = len(SL) + 2
T = [f'''<div class="t fc" id="pt-01"><img class="bgf" src="{G}senja__02-bungalow-bougainvillea.jpg" style="object-position:50% 30%" alt="">
  <div class="vt"></div><div class="vb"></div>
  <div class="fk">Pagi di taman · SunaRi</div>
  <div class="fh">Pagi di sini tidak pernah <em style="white-space:nowrap">buru-buru.</em></div>
  <div class="tm"><b>12.00</b><span>CHECK-OUT</span></div>
  <div class="fg">Geser pelan-pelan &nbsp;→</div><img class="fl" src="{LOGO_D}" alt=""></div>''']
for k, (img, pos, kick, t, sub) in enumerate(SL, 2):
    T.append(f'''<div class="t" id="pt-{k:02d}"><div class="ph"><img src="{G}senja__{img}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="kick">{kick}</div><div class="ttl emb">{t}</div><div class="sub">{sub}</div>
  <div class="bt"><span>SunaRi · Selayar</span><span class="h">{TAG}</span><span>{k:02d} / {N:02d}</span></div></div>''')
TIPS = ["Sarapan termasuk di semua kamar", "Set kopi &amp; teh di setiap kamar", "Check-out pukul 12.00 WITA", "Simpan &amp; tag teman pagi-mu"]
T.append(f'''<div class="t" id="pt-{N:02d}"><div style="position:absolute;inset:36px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:360px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:420px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Pagi yang pelan</div>
    <div class="emb" style="font-family:'Playfair Display',serif;font-size:80px;line-height:1.1;margin-top:14px">Taman ini <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:40px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:20px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:28px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:150px;text-align:center">
    <div style="font-weight:700;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:58px;color:#45301F;margin-top:8px"><i style="color:#A0603E">WhatsApp</i> {WA}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:96px;text-align:center;font-weight:600;font-size:19px;letter-spacing:.38em;text-transform:uppercase;color:#7A5039">Pantai Sunari · Selayar</div>
  <div style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:700;font-size:17px;letter-spacing:.2em;color:#C0592C">{TAG}</div></div>''')
(H / "pagi_taman.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
