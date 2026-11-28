"""Story Instagram "Pagi di SunaRi" (8 frame, 1080x1920), cerita suasana pagi yang tenang.
Run: python3 social/grade_pagi.py && python3 social/build_pagi_story.py && node social/render_pagi_story.js -> social/pagi-story/"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-cream.png"; P = "../assets/photos/graded/pagi__"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#E6C89B;color:#FBF4EC}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:680px;background:linear-gradient(180deg,rgba(80,54,42,.7),rgba(90,62,49,.35) 50%,rgba(90,62,49,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(0deg,rgba(70,46,36,.9),rgba(90,62,49,.55) 55%,rgba(90,62,49,0))}
.lg{position:absolute;left:50%;transform:translateX(-50%);top:290px;width:230px;filter:drop-shadow(0 2px 8px rgba(60,40,30,.55))}
.tx{position:absolute;left:90px;right:90px;bottom:430px;text-align:center;text-shadow:0 2px 16px rgba(50,32,24,.6)}
.l1{font-family:'Playfair Display',serif;font-weight:400;font-size:64px;line-height:1.2;color:#FBF4EC}
.l2{font-family:'Playfair Display',serif;font-style:italic;font-size:54px;line-height:1.25;color:#FDB15D;margin-top:14px}
.orn{display:flex;align-items:center;justify-content:center;gap:18px;margin-bottom:34px}
.orn i{display:block;width:90px;height:1px;background:linear-gradient(90deg,rgba(253,177,93,0),#FDB15D)}
.orn i:last-child{transform:scaleX(-1)}
.orn b{width:7px;height:7px;transform:rotate(45deg);border:1px solid #FDB15D}
.kk{font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FBF4EC;opacity:.92;margin-bottom:30px}
.top{top:560px;bottom:auto}
.vt2{position:absolute;left:0;right:0;top:0;height:1150px;background:linear-gradient(180deg,rgba(80,54,42,.72),rgba(90,62,49,.45) 55%,rgba(90,62,49,0))}
"""
# (foto, posisi, baris1, baris2, baris1 miring?)
F = [("01-nelayan-pagi.jpg", "50% 50%", "Selamat pagi dari Selayar.", "Laut masih setenang cermin.", True),
     ("02-perahu-nelayan-biru.jpg", "50% 50%", "Perahu nelayan melintas,", "menyapa pagi dengan riak pelan.", False),
     ("03-pulau-di-seberang.jpg", "50% 50%", "Di seberang, Pulau Gusung", "menunggu dengan sabar.", False),
     ("06-jalan-setapak-kamboja.jpg", "46% 50%", "Setapak batu dan kamboja", "mengantarmu pelan ke pantai.", False),
     ("12-meja-taman-portrait.jpg", "50% 50%", "Secangkir kopi atau teh,", "tanpa jadwal, tanpa terburu-buru.", False),
     ("04-kursi-santai.jpg", "58% 50%", "Kursi kayu menghadap laut", "selalu punya tempat untukmu.", False),
     ("03-taman-dari-teras.jpg", "30% 50%", "Dari teras bungalow,", "hari baru terasa begitu ringan.", False)]
T = []
for k, (img, pos, a, b, swap) in enumerate(F, 1):
    l1 = f'<div class="l2" style="margin:0 0 10px">{a}</div><div class="l1">{b}</div>' if swap else f'<div class="l1">{a}</div><div class="l2">{b}</div>'
    T.append(f'''<div class="s" id="pagi-{k:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  {'<div class="vt2"></div>' if k==1 else '<div class="vt"></div><div class="vb"></div>'}<img class="lg" src="{LOGO}" alt="">
  <div class="tx{" top" if k==1 else ""}">{'<div class="kk">Pagi di SunaRi</div>' if k==1 else ""}<div class="orn"><i></i><b></b><i></i></div>{l1}</div></div>''')
T.append(f'''<div class="s" id="pagi-08"><img class="bg" src="{P}05-meja-taman-view-laut.jpg" style="object-position:40% 50%" alt="">
  <div class="vt"></div><div class="vb" style="height:1100px;background:linear-gradient(0deg,rgba(70,46,36,.94),rgba(80,54,42,.72) 60%,rgba(90,62,49,0))"></div><img class="lg" src="{LOGO}" alt="">
  <div class="tx" style="bottom:420px"><div class="orn"><i></i><b></b><i></i></div>
    <div class="l1" style="font-size:64px">Selamat pagi dari SunaRi. ☀️</div>
    <div class="l2">Besok pagi, giliranmu menikmatinya.</div>
    <div style="margin-top:40px;font-weight:600;font-size:22px;letter-spacing:.36em;text-transform:uppercase;color:#FDB15D">Reservasi via WhatsApp</div>
    <div style="font-family:'Playfair Display',serif;font-size:60px;margin-top:8px">0821-8903-3044</div>
    <div style="margin-top:14px;font-weight:700;font-size:24px;letter-spacing:.14em;color:#FF8A5C">#SunaRiSelayar</div></div></div>''')
(H / "pagi_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
