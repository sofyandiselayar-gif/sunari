"""Versi Story Instagram (1080x1920) dari carousel "Pagi di Taman SunaRi": 5 frame ringkas, foto sama dengan feed,
gaya story SunaRi (seperti senja-cerita-story), zona aman atas/bawah ±250 px.
Run: python3 social/build_pagi_taman.py && python3 social/build_pagi_taman_story.py && node social/render_pagi_taman_story.js
-> social/pagi-taman-story/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
G = "../assets/photos/graded/"
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"
WA = "0821-8903-3044"; TAG = "#sunarisunsetmoment"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = (H / "build_senja_cerita_story.py").read_text().split('CSS = """')[1].split('"""')[0]
N = 5
TOPV = '<div class="vt" style="height:1050px;background:linear-gradient(180deg,rgba(20,12,6,.72),rgba(20,12,6,.4) 50%,rgba(20,12,6,0))"></div>'
def frame(k, img, pos, kick, t, sub, top=False, top_px=400, bottom=None):
    shade = TOPV if top else '<div class="vt"></div><div class="vb"></div>'
    place = f' style="top:{top_px}px;bottom:auto"' if top else (f' style="bottom:{bottom}px"' if bottom else '')
    return f'''<div class="s" id="pts-{k:02d}"><img class="bg" src="{G}{img}" style="object-position:{pos}" alt="">
  {shade}<img class="lg" src="{LOGO_D}" alt=""><div class="no">{k:02d} / {N:02d}</div>
  <div class="tx"{place}><div class="kick">{kick}</div><div class="ttl">{t}</div><div class="sub">{sub}</div></div></div>'''

T = [f'''<div class="s" id="pts-01"><img class="bg" src="{G}senja__02-bungalow-bougainvillea.jpg" style="object-position:50% 0%;transform:scale(1.12);transform-origin:50% 0%" alt="">
  <div class="vt" style="height:1000px;background:linear-gradient(180deg,rgba(20,12,6,.72),rgba(20,12,6,.5) 55%,rgba(20,12,6,0))"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="top:420px;bottom:auto"><div class="kick" style="color:#FBF4EC">Pagi di taman · SunaRi</div>
    <div class="ttl" style="font-size:104px">Pagi di sini tidak pernah <em style="white-space:nowrap">buru-buru.</em></div></div>
  <div class="tx"><div style="font-family:'Playfair Display',serif;font-size:170px;line-height:1">12.00<span style="font-family:Montserrat;font-weight:700;font-size:30px;letter-spacing:.3em;margin-left:18px">CHECK-OUT</span></div>
    <div class="kick" style="color:#FBF4EC;margin-top:26px">Ketuk, pagi masih panjang &nbsp;→</div></div></div>''',
     frame(2, "senja__03-taman-dari-teras-bungalow.jpg", "45% 50%", "Dari teras", 'Buka pintu, <em>taman menyapa</em>',
           "Jalan batu dan bougenvil di depan mata."),
     frame(3, "senja__06-jalan-setapak-kamboja.jpg", "50% 50%", "Jalan pagi", 'Setapak di bawah <em>kamboja</em>',
           "Berjalan pelan, tanpa tujuan, tanpa jam."),
     frame(4, "senja__08-meja-taman-kamboja-a.jpg", "45% 50%", "Sarapan", 'Kopi di <em>meja taman</em>',
           "Sarapan sudah termasuk. Setelahnya, bawa kopimu ke meja di bawah bunga.", top=True)]
TIPS = ["Sarapan termasuk di semua kamar", "Set kopi &amp; teh di setiap kamar", "Check-out pukul 12.00 WITA", "Tanya kamar &amp; jemputan lewat WhatsApp"]
T.append(f'''<div class="s" id="pts-05" style="background:#FBF4EC"><div style="position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:290px;width:400px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:620px;text-align:center;color:#45301F">
    <div style="font-weight:700;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Pagi yang pelan</div>
    <div style="font-family:'Playfair Display',serif;font-size:96px;line-height:1.1;margin-top:16px;text-shadow:0 1.5px 0 #fff">Taman ini <em style="color:#A0603E">menunggumu</em></div>
    <div style="margin-top:44px;border-top:1.5px solid rgba(138,95,72,.3)">{"".join(f'<div style="padding:24px 0;border-bottom:1.5px solid rgba(138,95,72,.3);font-size:32px">{x}</div>' for x in TIPS)}</div></div>
  <div style="position:absolute;left:0;right:0;bottom:330px;text-align:center">
    <div style="font-weight:700;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#7A5039">Info &amp; reservasi</div>
    <div style="font-family:'Playfair Display',serif;font-size:66px;color:#45301F;margin-top:10px"><i style="color:#A0603E">WhatsApp</i> {WA}</div>
    <div style="font-weight:700;font-size:20px;letter-spacing:.2em;color:#C0592C;margin-top:20px">{TAG}</div></div></div>''')
(H / "pagi_taman_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
