"""Story Instagram (1080x1920) "Selamat Hari Jadi Selayar" (5 frame), tema SunaRi.
Run: python3 social/build_harijadi_story.py && node social/render_harijadi_story.js -> social/harijadi-story/"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color.png"; LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#120c08;color:#FBF4EC}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vt{position:absolute;left:0;right:0;top:0;height:800px;background:linear-gradient(180deg,rgba(14,8,4,.7),rgba(14,8,4,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(0deg,rgba(14,8,4,.88),rgba(14,8,4,.55) 55%,rgba(14,8,4,0))}
.lg{position:absolute;left:76px;top:250px;width:220px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.55))}
.tx{position:absolute;left:76px;right:76px;bottom:300px;text-shadow:0 2px 14px rgba(0,0,0,.55)}
.kick{font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#FDB15D}
.ttl{font-family:'Playfair Display',serif;font-size:96px;line-height:1.06;margin-top:20px}
.sub{font-size:36px;line-height:1.45;margin-top:22px;opacity:.95}
em{color:#FDB15D}
.blur{position:absolute;inset:-60px;width:calc(100% + 120px);height:calc(100% + 120px);object-fit:cover;filter:blur(38px) brightness(.55) saturate(1.15)}
.wide{position:absolute;left:0;width:1080px;height:810px;object-fit:cover;-webkit-mask-image:linear-gradient(180deg,transparent,#000 9%,#000 91%,transparent)}
"""
def fr(n, img, pos, kick, ttl, sub):
    return f'''<div class="s" id="story-{n:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  <div class="vt"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx"><div class="kick">{kick}</div><div class="ttl">{ttl}</div><div class="sub">{sub}</div></div></div>'''
def wide(n, img, top, kick, ttl, sub, extra=""):
    return f'''<div class="s" id="story-{n:02d}"><img class="blur" src="{P}{img}" alt=""><img class="lg" src="{LOGO_D}" alt="">
  <img class="wide" src="{P}{img}" style="top:{top}px" alt="">
  <div class="tx" style="top:{top+850}px;bottom:auto"><div class="kick">{kick}</div><div class="ttl">{ttl}</div>{f'<div class="sub">{sub}</div>' if sub else ""}</div>{extra}</div>'''
T = [f'''<div class="s" id="story-01"><img class="bg" src="{P}senja/60-tamu-meja-bawah-daun-1742.jpg" style="transform:scale(1.1);transform-origin:50% 0" alt="">
  <div class="vt" style="height:520px"></div><div class="vb" style="height:1000px"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="bottom:380px"><div class="kick">29 November</div>
    <div class="ttl" style="font-size:124px;line-height:1.02">Selamat Hari Jadi <em>Selayar.</em></div></div>
  <div style="position:absolute;left:76px;bottom:300px;font-weight:600;font-size:22px;letter-spacing:.38em;text-transform:uppercase;color:#FBF4EC">Ketuk untuk lanjut &nbsp;→</div></div>''',
 fr(2, "pantai/02-perahu-nelayan-biru.jpg", "50% 50%", "Untuk Selayar", "Laut yang <em>jernih</em>", "Tempat nelayan pulang membawa cerita, dan kami belajar sabar."),
 fr(3, "pantai/03-pulau-di-seberang.jpg", "50% 50%", "Untuk Selayar", "Pulau-pulau yang <em>setia</em>", "Dari pantai kami, Pulau Gusung selalu terlihat menunggu."),
 wide(4, "senja/58-siluet-tamu-pantai-senja-a.jpg", 400, "Untuk Selayar", "Senja yang selalu <em>pulang</em>", "Setiap sore, kita berhenti sejenak untuk menyaksikannya."),
 wide(5, "senja/59-siluet-tamu-pantai-senja-b.jpg", 400, "Untuk Selayar", "Bersama, menghadap <em>laut</em>", "Keluarga, sahabat, dan tamu, semua menunggu matahari yang sama."),
 f'''<div class="s" id="story-06" style="background:#FBF4EC;color:#45301F"><div style="position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:330px;width:420px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:760px;text-align:center">
    <div style="font-weight:600;font-size:24px;letter-spacing:.4em;text-transform:uppercase;color:#7A5039">Dari SunaRi, untuk</div>
    <div style="font-family:'Playfair Display',serif;font-size:120px;line-height:1.05;margin-top:18px;text-shadow:0 1.5px 0 #fff"><i style="color:#A0603E">Selayar</i></div>
    <div style="font-size:34px;line-height:1.5;margin-top:40px">Terima kasih sudah menjadi rumah bagi senja, laut, dan semua yang datang.</div>
    <div style="font-family:'Playfair Display',serif;font-style:italic;font-size:44px;color:#A0603E;margin-top:50px">Where every day ends beautifully.</div></div>
  <div style="position:absolute;left:0;right:0;bottom:330px;text-align:center">
    <div style="font-weight:700;font-size:22px;letter-spacing:.2em;color:#C0592C">#HariJadiSelayar &nbsp; #SunaRiSelayar</div></div></div>''']
# Versi 1 frame (1 foto saja)
T.append(f'''<div class="s" id="harijadi-single"><img class="bg" src="{P}senja/60-tamu-meja-bawah-daun-1742.jpg" style="transform:scale(1.1);transform-origin:50% 0" alt="">
  <div class="vt" style="height:520px"></div><div class="vb" style="height:1150px;background:linear-gradient(0deg,rgba(14,8,4,.92),rgba(14,8,4,.65) 55%,rgba(14,8,4,0))"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="bottom:290px"><div class="kick">29 November</div>
    <div class="ttl" style="font-size:120px;line-height:1.02">Selamat Hari Jadi <em>Selayar.</em></div>
    <div class="sub" style="font-size:34px">Terima kasih sudah menjadi rumah bagi senja, laut, dan semua yang datang.</div>
    <div style="margin-top:34px;padding-top:26px;border-top:1.5px solid rgba(251,244,236,.35);display:flex;justify-content:space-between;align-items:baseline">
      <span style="font-family:'Playfair Display',serif;font-style:italic;font-size:36px;color:#FDB15D">Dari SunaRi, untuk Selayar</span>
      <span style="font-weight:600;font-size:20px;letter-spacing:.18em;opacity:.85">#HariJadiSelayar</span></div></div></div>''')
# Variasi 2: foto berbingkai di atas Shell Cream (foto yang sama)
T.append(f'''<div class="s" id="harijadi-single-2" style="background:#FBF4EC;color:#45301F">
  <img src="{P}senja/60-tamu-meja-bawah-daun-1742.jpg" style="position:absolute;left:72px;top:250px;width:936px;height:1000px;object-fit:cover;object-position:50% 9%" alt="">
  <img src="{LOGO_D}" style="position:absolute;left:112px;top:290px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="">
  <div style="position:absolute;left:72px;right:72px;top:1310px;text-align:center">
    <div style="font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;color:#7A5039"><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:linear-gradient(90deg,#FDB15D,#FF8A5C);margin-right:16px;vertical-align:middle"></span>29 November</div>
    <div style="font-family:'Playfair Display',serif;font-size:90px;line-height:1.05;margin-top:18px">Selamat Hari Jadi<br><em style="color:#A0603E">Selayar</em></div>
    <div style="width:120px;margin:30px auto 0;border-top:1.5px solid rgba(138,95,72,.45)"></div>
    <div style="font-family:'Playfair Display',serif;font-style:italic;font-size:36px;color:#A0603E;margin-top:26px">Dari SunaRi, untuk Selayar</div>
    <div style="font-weight:700;font-size:20px;letter-spacing:.2em;color:#C0592C;margin-top:18px">#HariJadiSelayar &nbsp; #SunaRiSelayar</div></div></div>''')
(H / "harijadi_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
