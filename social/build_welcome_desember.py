"""Carousel "Welcome Desember" (3 slide, 1080x1350) memakai panduan 6 template feed SunaRi:
slide 1 garis-tipis, slide 2 lengkung, slide 3 panorama.
Run: python3 social/build_welcome_desember.py && node social/render_welcome_desember.js -> social/welcome-desember/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
R = H.parent / "assets/photos"

# --- color grading (look SunaRi, sama dengan grade_senja_cerita.py, resolusi lebih besar untuk render 2x) ---
src = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0]
src = src.replace("im.thumbnail((1800, 1800))", "im.thumbnail((2600, 2600))")
ns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(src, ns)
PHOTOS = {"64-kayak-double-bawah-matahari-1750.jpg": .45, "29-dua-kursi-menghadap-senja.jpg": .45, "32-payung-lampu-senja-1751.jpg": .4}
for f, s in PHOTOS.items(): ns["grade"]("senja/" + f, s)
P = "../assets/photos/graded/senja__"
WA = "0821-8903-3044"

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1350px;margin:30px auto;background:#FBF4EC;color:#5A3E31}
.pf{font-family:'Playfair Display',serif;font-weight:400}
.pf em{font-style:italic;color:#A67C64}
.lb{font-weight:500;text-transform:uppercase;letter-spacing:.42em;font-size:19px;color:#A67C64}
.mk{position:absolute;left:0;right:0;text-align:center}
.mk svg{display:block;margin:0 auto}
.mk .n{font-family:'Playfair Display',serif;font-style:italic;font-size:34px;line-height:1.1;margin-top:6px}
.mk .s{font-weight:500;font-size:12.5px;letter-spacing:.46em;text-transform:uppercase;margin-top:6px}
/* garis-tipis */
.gt .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.gt .vt{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(25,12,5,.45),rgba(25,12,5,0))}
.gt .vb{position:absolute;left:0;right:0;bottom:0;height:360px;background:linear-gradient(0deg,rgba(25,12,5,.5),rgba(25,12,5,0))}
.gt .ln{position:absolute;inset:40px;border:1.5px solid rgba(251,244,236,.75)}
.gt .tx{position:absolute;left:0;right:0;top:118px;text-align:center;color:#FBF4EC;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.gt .lb{color:#FBF4EC}
.gt .dv{display:flex;align-items:center;justify-content:center;gap:12px;margin:26px 0 30px}
.gt .dv i{display:block;width:70px;height:1.5px;background:rgba(251,244,236,.85)}
.gt .dv b{display:block;width:7px;height:7px;border-radius:50%;background:#FBF4EC}
.gt .pf{font-size:104px;line-height:1.08}
.gt .pf em{color:#FBF4EC}
.gt .mk{color:#FBF4EC;bottom:84px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}
/* lengkung */
.lk .arc-o{position:absolute;left:174px;top:158px;width:732px;height:854px;border:1.5px solid rgba(166,124,100,.55);border-radius:366px 366px 0 0;border-bottom:none}
.lk .arc{position:absolute;left:190px;top:174px;width:700px;height:838px;border-radius:350px 350px 0 0;overflow:hidden}
.lk .arc img{width:100%;height:100%;object-fit:cover}
/* panorama */
.pn .fr{position:absolute;left:52px;right:52px;top:398px;height:672px;border:1.5px solid rgba(166,124,100,.5);padding:14px;background:#FBF4EC}
.pn .fr img{width:100%;height:100%;object-fit:cover;display:block}
"""
def mark(color, bottom, scale=1.0):
    return f'''<div class="mk" style="bottom:{bottom}px;color:{color};transform:scale({scale});transform-origin:50% 100%">
  <svg width="46" height="46" viewBox="0 0 46 46" fill="none" stroke="{color}" stroke-width="1.6"><circle cx="23" cy="23" r="21"/>
  <path d="M14 24a9 9 0 0 1 18 0"/><path d="M10 29c3-2 5-2 8 0s5 2 8 0 5-2 8 0 3 1 3 1"/><path d="M13 34c2.5-1.6 4.5-1.6 7 0s4.5 1.6 7 0 4.5-1.6 7 0"/></svg>
  <div class="n">SunaRi</div><div class="s">Beach Resort · Selayar</div></div>'''

T = [
# 1. garis-tipis: sambutan
f'''<div class="t gt" id="wd-01"><img class="bg" src="{P}64-kayak-double-bawah-matahari-1750.jpg" style="object-position:50% 82%" alt="">
  <div class="vt"></div><div class="vb"></div><div class="ln"></div>
  <div class="tx"><div class="lb">Pantai · Senja · Desember</div><div class="dv"><i></i><b></b><i></i></div>
    <div class="pf">Selamat datang,<br><em>Desember.</em></div></div>
  {mark("#FBF4EC", 84, 1.15)}</div>''',
# 2. lengkung: jam senja Desember
f'''<div class="t lk" id="wd-02"><div class="lb" style="position:absolute;left:0;right:0;top:92px;text-align:center">Senja di bulan Desember</div>
  <div class="arc-o"></div><div class="arc"><img src="{P}29-dua-kursi-menghadap-senja.jpg" style="object-position:50% 45%" alt=""></div>
  <div class="pf" style="position:absolute;left:0;right:0;top:1040px;text-align:center;font-size:60px;line-height:1.15">Dua kursi menghadap laut,<br><em>senja sekitar pukul 18.00.</em></div>
  {mark("#A67C64", 46, .8)}</div>''',
# 3. panorama: ajakan halus libur akhir tahun
f'''<div class="t pn" id="wd-03"><div class="lb" style="position:absolute;left:0;right:0;top:96px;text-align:center">Libur akhir tahun</div>
  <div class="pf" style="position:absolute;left:0;right:0;top:156px;text-align:center;font-size:72px;line-height:1.12">Tutup tahun ini<br><em>di tepi pantai.</em></div>
  <div class="fr"><img src="{P}32-payung-lampu-senja-1751.jpg" style="object-position:50% 50%" alt=""></div>
  <div style="position:absolute;left:0;right:0;top:1104px;text-align:center;font-weight:500;font-size:19px;letter-spacing:.3em;text-transform:uppercase;color:#A67C64">Reservasi · WhatsApp {WA}</div>
  {mark("#A67C64", 40, .8)}</div>''',
]
(H / "welcome_desember.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T))
