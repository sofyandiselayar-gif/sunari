"""Story Instagram 1 slide "Senja di SunaRi" (1080x1920).
Run: python3 social/build_story_senja_satu.py && node social/render_story_senja_satu.js -> social/story-senja-satu/"""
import pathlib
H = pathlib.Path(__file__).parent
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;background:#1a0f0a;color:#FBF4EC}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:40% 50%}
.vt{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(40,18,8,.5),rgba(40,18,8,.18) 70%,rgba(40,18,8,0))}
.vb{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(14,8,5,.85),rgba(14,8,5,0))}
.fr{position:absolute;inset:36px;border:1.5px solid rgba(251,244,236,.55)}
.lb{position:absolute;top:262px;left:0;right:0;text-align:center;font-weight:600;font-size:22px;letter-spacing:.42em;text-transform:uppercase;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.lg{position:absolute;left:50%;transform:translateX(-50%);top:300px;width:230px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))}
.tx{position:absolute;left:90px;right:90px;top:330px;text-align:center;text-shadow:0 2px 16px rgba(0,0,0,.6)}
.orn{display:flex;align-items:center;justify-content:center;gap:18px;margin:0 0 30px}
.orn i{display:block;width:90px;height:1px;background:linear-gradient(90deg,rgba(251,244,236,0),#FBF4EC)}
.orn i:last-child{transform:scaleX(-1)}
.orn b{width:8px;height:8px;transform:rotate(45deg);border:1.5px solid #FBF4EC}
.l1{font-family:'Playfair Display',serif;font-size:84px;line-height:1.12}
.l2{font-family:'Playfair Display',serif;font-style:italic;font-size:84px;line-height:1.12;color:#FBF4EC}
.sub{margin-top:30px;font-size:27px;line-height:1.55;font-weight:500;color:rgba(251,244,236,.92)}
.ft{position:absolute;left:0;right:0;bottom:285px;text-align:center}.tag{font-weight:600;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D}
"""
HTML = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="s" id="story-senja-satu"><img class="bg" src="../assets/photos/senja/54-payung-lampu-matahari-1751.jpg" alt="">
<div class="vt"></div><div class="vb"></div><div class="fr"></div>
<div class="lb">Pantai · Senja · Tenang</div>
<div class="tx">
<div class="l1">Tempat senja</div><div class="l2">pulang.</div>
<div class="orn" style="margin:36px 0 0"><i></i><b></b><i></i></div><div class="sub">Lampu mulai menyala, matahari turun pelan.<br>Sore yang tak perlu terburu-buru.</div>
</div><div class="ft"><div class="tag">SunaRi Beach Resort · Selayar</div></div></div></body></html>'''
(H / "story_senja_satu.html").write_text(HTML)
