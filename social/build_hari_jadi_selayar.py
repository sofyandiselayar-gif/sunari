"""Feed (1080x1440) + Story (1080x1920) "Selamat Hari Jadi Kepulauan Selayar ke-421", tema SunaRi
(Shell Cream, foto berbingkai, Playfair + Montserrat, pita Sandy Shore, teks Driftwood Deep, aksen Coral). Soft selling.
Run: python3 social/build_hari_jadi_selayar.py && node social/render_hari_jadi_selayar.js -> social/hari-jadi-selayar/*.png"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/senja/35-matahari-cakrawala-1751.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;margin:30px auto;background:#FBF4EC;color:#45301F;text-align:center}
.frame{position:absolute;inset:30px;border:1.5px solid rgba(138,95,72,.4);border-radius:6px}
.ph{position:absolute;left:60px;right:60px;top:60px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(90,62,49,.18)}
.ph img.bg{width:100%;height:100%;object-fit:cover}
.ph .lg{position:absolute;left:28px;top:26px;width:210px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.bd{position:absolute;left:50%;transform:translateX(-50%);width:210px;height:210px;border-radius:50%;background:#FBF4EC;border:2px solid #E6C89B;box-shadow:0 8px 24px rgba(90,62,49,.2);display:flex;flex-direction:column;align-items:center;justify-content:center}
.bd small{font-weight:700;font-size:14px;letter-spacing:.3em;text-transform:uppercase;color:#7A5039;margin-left:.3em}
.bd b{font-family:'Playfair Display',serif;font-weight:500;font-size:84px;line-height:1;color:#C0592C;margin-top:6px}
.kick{position:absolute;left:0;right:0;font-weight:700;font-size:21px;letter-spacing:.42em;text-transform:uppercase;color:#C0592C;margin-left:.2em}
.ttl{position:absolute;left:60px;right:60px;font-family:'Playfair Display',serif;font-size:76px;line-height:1.1;text-shadow:0 1.5px 0 rgba(255,255,255,.85),0 2px 4px rgba(90,62,49,.22)}
.ttl em{font-style:italic;color:#A0603E}
.sub{position:absolute;left:90px;right:90px;font-size:29px;line-height:1.5;color:#4A3426}
.band{position:absolute;left:60px;right:60px;background:#E6C89B;border-radius:14px;display:flex;justify-content:center;align-items:center;gap:22px;font-weight:700;font-size:21px;letter-spacing:.26em;text-transform:uppercase;color:#45301F}
.band i{width:8px;height:8px;transform:rotate(45deg);background:#C0592C}
.bt{position:absolute;left:64px;right:64px;display:flex;justify-content:space-between;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:#7A5039;padding-top:18px;border-top:1.5px solid rgba(138,95,72,.3)}
.bt .h{color:#C0592C;letter-spacing:.12em;text-transform:none}
"""
def card(id_, h, ph, pos, y):
    # y: offsets dasar blok teks di bawah foto
    return f'''<div class="t" id="{id_}" style="height:{h}px"><div class="frame"></div>
  <div class="ph" style="height:{ph}px"><img class="bg" src="{P}" style="object-position:{pos}" alt=""><img class="lg" src="{LOGO_D}" alt=""></div>
  <div class="bd" style="top:{60+ph-105}px"><small>Hari Jadi ke</small><b>421</b></div>
  <div class="kick" style="top:{60+ph+142}px">Dirgahayu</div>
  <div class="ttl" style="top:{60+ph+190}px">Selamat <em>Hari Jadi</em><br>Kepulauan Selayar</div>
  <div class="sub" style="top:{60+ph+400}px">Dari tepi pantai kami, terima kasih untuk setiap senja yang membuat Selayar terasa seperti rumah.</div>
  <div class="band" style="top:{60+ph+530}px;height:74px"><i></i>29 November 2026<i></i></div>
  <div class="bt" style="bottom:50px"><span>SunaRi · Selayar</span><span class="h">#sunarisunsetmoment</span></div></div>'''
feed = card("hari-jadi-feed", 1440, 640, "50% 72%", 0)
story = card("hari-jadi-story", 1920, 1040, "50% 70%", 0)
for name, body in (("hari_jadi_selayar.html", feed), ("hari_jadi_selayar_story.html", story)):
    (H / name).write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>')
