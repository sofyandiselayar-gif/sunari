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
"""
def fr(n, img, pos, kick, ttl, sub):
    return f'''<div class="s" id="story-{n:02d}"><img class="bg" src="{P}{img}" style="object-position:{pos}" alt="">
  <div class="vt"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx"><div class="kick">{kick}</div><div class="ttl">{ttl}</div><div class="sub">{sub}</div></div></div>'''
T = [f'''<div class="s" id="story-01"><img class="bg" src="{P}senja/59-siluet-tamu-pantai-senja-b.jpg" style="object-position:37% 50%" alt="">
  <div class="vt" style="height:600px"></div><div class="vb"></div><img class="lg" src="{LOGO_D}" alt="">
  <div class="tx" style="bottom:380px"><div class="kick">29 November</div>
    <div class="ttl" style="font-size:132px;line-height:1.02">Selamat Hari Jadi <em>Selayar.</em></div></div>
  <div style="position:absolute;left:76px;bottom:300px;font-weight:600;font-size:22px;letter-spacing:.38em;text-transform:uppercase;color:#FBF4EC">Ketuk untuk lanjut &nbsp;→</div></div>''',
 fr(2, "pantai/02-perahu-nelayan-biru.jpg", "50% 50%", "Untuk Selayar", "Laut yang <em>jernih</em>", "Tempat nelayan pulang membawa cerita, dan kami belajar sabar."),
 fr(3, "pantai/03-pulau-di-seberang.jpg", "50% 50%", "Untuk Selayar", "Pulau-pulau yang <em>setia</em>", "Dari pantai kami, Pulau Gusung selalu terlihat menunggu."),
 fr(4, "senja/58-siluet-tamu-pantai-senja-a.jpg", "34.6% 50%", "Untuk Selayar", "Senja yang selalu <em>pulang</em>", "Setiap sore, kita berhenti sejenak untuk menyaksikannya."),
 f'''<div class="s" id="story-05" style="background:#FBF4EC;color:#45301F"><div style="position:absolute;left:40px;right:40px;top:200px;bottom:200px;border:1.5px solid rgba(138,95,72,.4)"></div>
  <img src="{LOGO}" style="position:absolute;left:50%;transform:translateX(-50%);top:330px;width:420px" alt="">
  <div style="position:absolute;left:100px;right:100px;top:760px;text-align:center">
    <div style="font-weight:600;font-size:24px;letter-spacing:.4em;text-transform:uppercase;color:#7A5039">Dari SunaRi, untuk</div>
    <div style="font-family:'Playfair Display',serif;font-size:120px;line-height:1.05;margin-top:18px;text-shadow:0 1.5px 0 #fff"><i style="color:#A0603E">Selayar</i></div>
    <div style="font-size:34px;line-height:1.5;margin-top:40px">Terima kasih sudah menjadi rumah bagi senja, laut, dan semua yang datang.</div>
    <div style="font-family:'Playfair Display',serif;font-style:italic;font-size:44px;color:#A0603E;margin-top:50px">Where every day ends beautifully.</div></div>
  <div style="position:absolute;left:0;right:0;bottom:330px;text-align:center">
    <div style="font-weight:700;font-size:22px;letter-spacing:.2em;color:#C0592C">#HariJadiSelayar &nbsp; #SunaRiSelayar</div></div></div>''']
(H / "harijadi_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
