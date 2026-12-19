"""Sorotan (Highlight) Instagram Traditional Massage: 5 slide Story yang saling menyambung + sampul sorotan.
Satu kanvas 5400x1920 dipotong menjadi 5 frame 1080x1920; garis emas, bukit pasir latar, dan cahaya hangat
melintasi batas antar-slide. Font SunaRi (Playfair Display + Montserrat), foto grading SunaRi.
Run: python3 social/build_massage_highlight.py && node social/render_massage_highlight.js
-> social/highlight-massage/*.png"""
import pathlib
from build_massage_story_anotasi import WA, IG, INCL, CREAM, CORAL, GOLD, DEEP, SAND, BG, FONTS, FADE, PHONE
H = pathlib.Path(__file__).parent
W = 1080
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#888;font-family:Montserrat,sans-serif;color:{CREAM}}}
#strip{{width:{5 * W}px;height:1920px;position:relative;overflow:hidden;background:
 radial-gradient(ellipse 900px 700px at 1080px 1500px,rgba(255,138,92,.16),transparent 70%),
 radial-gradient(ellipse 900px 700px at 3240px 1400px,rgba(253,177,93,.13),transparent 70%),
 radial-gradient(ellipse 900px 800px at 4860px 900px,rgba(255,138,92,.14),transparent 70%),
 linear-gradient(90deg,#1E100A,#26140C 25%,#1E100A 50%,#28160D 75%,#1E100A)}}
.a{{position:absolute}}
.ph1{{left:0;top:150px;width:{W}px;height:1350px;background:url(../assets/photos/graded/spa__02-pijat-punggung.jpg) 0 0/100% 100%;-webkit-mask-image:{FADE};mask-image:{FADE}}}
.lg{{width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.k{{font-size:19px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD}}}
.pf{{font-family:'Playfair Display',serif;font-weight:400}}
.t1{{left:60px;top:1150px;text-shadow:0 2px 16px rgba(0,0,0,.5)}}
.t1 h1{{font-size:132px;line-height:.98;margin-top:14px}} .t1 h1 i{{color:{GOLD}}}
.t1 p{{font-size:40px;font-weight:300;margin-top:18px}}
.swipe{{font-size:17px;font-weight:500;letter-spacing:.32em;text-transform:uppercase;color:{SAND}}}
.arch{{width:760px;height:960px;border-radius:380px 380px 28px 28px;background-repeat:no-repeat;background-size:cover;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.archo{{width:800px;height:1000px;border-radius:400px 400px 40px 40px;border:2px solid rgba(253,177,93,.55)}}
.num{{font-size:150px;font-style:italic;color:{GOLD};line-height:1;text-shadow:0 4px 20px rgba(0,0,0,.5)}}
.cap{{width:{W - 120}px}}
.cap .k{{margin-bottom:10px}}
.cap h2{{font-size:84px;line-height:1.02}} .cap h2 i{{color:{GOLD}}}
.cap p{{font-size:28px;line-height:1.5;color:#F3E6D2;margin-top:16px}}
.hw{{font-family:'Playfair Display',serif;font-style:italic;font-size:38px;line-height:1.1;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
.d5{{left:{4 * W + 70}px;top:260px;width:{W - 140}px;text-align:center}}
.d5 .lg{{width:300px}}
.d5 h2{{font-size:118px;line-height:1;margin-top:12px}} .d5 h2 i{{color:{GOLD}}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);margin-top:72px;border:1px solid rgba(230,200,155,.45);border-radius:26px;background:rgba(251,244,236,.05)}}
.cards>div{{padding:36px 8px}} .cards>div+div{{border-left:1px solid rgba(230,200,155,.35)}}
.cards small{{display:block;font-size:16px;letter-spacing:.24em;text-transform:uppercase;color:{SAND}}}
.cards b{{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:46px;margin-top:10px;color:{GOLD}}}
.cards span{{display:block;font-size:20px;margin-top:4px;color:#F3E6D2}}
.inc{{margin-top:72px}}
.inc ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:18px 30px;margin-top:24px;text-align:left;font-size:27px;font-weight:500;padding-left:80px}}
.inc li::before{{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:14px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
.note{{font-family:'Playfair Display',serif;font-style:italic;font-size:44px;margin-top:66px}}
.btn{{display:inline-flex;align-items:center;gap:12px;background:{CORAL};color:{DEEP};font-weight:600;font-size:28px;padding:18px 34px;border-radius:50px;margin-top:36px}}
.ig{{font-size:21px;letter-spacing:.08em;color:{SAND};margin-top:22px}}
#cover{{width:{W}px;height:1920px;margin-top:40px;background:#FBF4EC;display:flex;align-items:center;justify-content:center}}
#cover .ring{{width:860px;height:860px;border:7px solid #A67C64;border-radius:50%;display:flex;align-items:center;justify-content:center}}
"""
ARW = f'fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
def arrow(d, tip, h1, h2):
    x, y = tip
    return f'<path d="{d}" {ARW}/><path d="M{x} {y} l {h1[0]} {h1[1]} M{x} {y} l {h2[0]} {h2[1]}" {ARW}/>'

# garis emas yang menyambung kelima slide (melengkung di bawah tiap lengkung foto, naik di sambungan)
X = lambda i, x: i * W + x
pts = [(60, 1690), (W, 1560)]
for k in (1, 2, 3):
    pts += [(k * W + 540, 1690), ((k + 1) * W, 1560)]
pts.append((4 * W + 200, 1600))
path = f"M {pts[0][0]} {pts[0][1]}" + "".join(
    f" C {a[0] + (b[0] - a[0]) / 2} {a[1]}, {b[0] - (b[0] - a[0]) / 2} {b[1]}, {b[0]} {b[1]}" for a, b in zip(pts, pts[1:]))
nodes = [(k * W, 1560) for k in (1, 2, 3, 4)] + [pts[-1]]
DUNE = (f"M0 1920 L0 1780 C 900 1700, 1600 1860, {W * 2} 1770 S {W * 3 + 200} 1690, {W * 4} 1780 "
        f"S {W * 5 - 200} 1720, {W * 5} 1760 L {W * 5} 1920 Z")
svg = f'''<svg class="a" style="left:0;top:0" width="{5 * W}" height="1920" viewBox="0 0 {5 * W} 1920">
<defs><linearGradient id="dn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{SAND}" stop-opacity=".10"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".16"/><stop offset="1" stop-color="{CORAL}" stop-opacity=".12"/></linearGradient></defs>
<path d="{DUNE}" fill="url(#dn)"/>
<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round" opacity=".9"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{BG}" stroke="{GOLD}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="4" fill="{CORAL}"/>' for x, y in nodes)}
</svg>'''

SLIDES = [
 (1, "04-pijat-kepala.jpg", "50% 52%", "Area pijat · 1", 'Kepala &amp; <i>wajah</i>',
  "Pijatan lembut di kulit kepala, pelipis, dan dahi untuk pikiran yang lebih tenang.",
  ("Sentuhan lembut<br>di pelipis", 600, 300), arrow("M760 400 C 760 440, 740 470, 700 492", (700, 492), (20, -9), (8, -20))),
 (2, "05-pijat-tangan.jpg", "75% 40%", "Area pijat · 2", 'Tangan &amp; <i>lengan</i>',
  "Telapak, jari, dan lengan dipijat dengan minyak, pas setelah mendayung atau berenang.",
  ("Minyak pijat di<br>setiap gerakan", 640, 300), arrow("M760 400 C 760 450, 730 480, 680 500", (680, 500), (20, -9), (8, -20))),
 (3, "03-pijat-kaki.jpg", "50% 40%", "Area pijat · 3", 'Telapak <i>kaki</i>',
  "Setelah seharian di pasir pantai, pijatan di telapak dan tumit bikin langkah terasa ringan.",
  ("Langkah terasa<br>ringan kembali", 660, 300), arrow("M780 400 C 780 440, 760 470, 720 492", (720, 492), (20, -9), (8, -20))),
]
parts = [svg]
# slide 1: sampul
parts.append(f'''<div class="a ph1"></div>
<div class="a" style="left:0;top:0;width:{W}px;height:1920px;background:linear-gradient(180deg,rgba(28,14,7,.55) 0%,rgba(28,14,7,0) 22%,rgba(28,14,7,0) 45%,rgba(28,14,7,.75) 62%,rgba(28,14,7,0) 100%)"></div>
<img class="a lg" style="left:60px;top:240px" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="a k" style="left:560px;width:460px;top:278px;text-align:right">Spa &amp; Wellness</div>
<div class="a t1"><div class="k">Lelah seharian?</div><h1 class="pf">Traditional<br><i>Massage</i></h1><p>saatnya dimanjakan di SunaRi</p></div>
<div class="a swipe" style="left:60px;top:1590px">Geser untuk melihat area pijat</div>''')
for i, img, pos, kick, title, text, note, arw in SLIDES:
    ox = i * W
    parts.append(f'''<div class="a archo" style="left:{ox + 140}px;top:250px"></div>
<div class="a arch" style="left:{ox + 160}px;top:270px;background-image:url(../assets/photos/graded/spa__{img});background-position:{pos}"></div>
<div class="a pf num" style="left:{ox + 60}px;top:200px">0{i}</div>
<svg class="a" style="left:{ox}px;top:0;filter:drop-shadow(0 2px 4px rgba(0,0,0,.6))" width="{W}" height="1920" viewBox="0 0 {W} 1920">{arw}</svg>
<div class="a hw" style="left:{ox + note[1]}px;top:{note[2]}px">{note[0]}</div>
<div class="a cap" style="left:{ox + 60}px;top:1262px"><div class="k">{kick}</div><h2 class="pf">{title}</h2><p>{text}</p></div>''')
# slide 5: detail paket
parts.append(f'''<div class="a d5"><img class="lg" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="k" style="margin-top:56px">Detail paket</div><h2 class="pf">Traditional<br><i>Massage</i></h2>
<div class="cards"><div><small>Durasi</small><b>60–90</b><span>menit</span></div>
<div><small>Jam layanan</small><b>15.00–21.00</b><span>WITA</span></div>
<div><small>Layanan</small><b>Full body</b><span>massage</span></div></div>
<div class="inc"><div class="k">Termasuk</div><ul>{"".join(f"<li>{x}</li>" for x in INCL)}</ul></div>
<div class="note">Khusus tamu menginap</div>
<div class="btn">{PHONE}Reservasi {WA}</div><div class="ig">{IG}</div></div>''')

# sampul sorotan: model sama dengan sampul sorotan SunaRi lain (konten-system/output/highlight-outbound/cover.html)
D = "#A67C64"
ST = f'fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
COVER = f'''<div id="cover"><div class="ring"><svg viewBox="0 0 200 200" width="620" height="620">
<path d="M112 30 C 112 30 98 48 98 57 a14 14 0 0 0 28 0 C 126 48 112 30 112 30 Z" fill="{D}"/>
<g {ST}><circle cx="46" cy="98" r="13"/><path d="M62 104 Q 108 88 160 106"/>
<line x1="26" y1="122" x2="174" y2="122"/><line x1="40" y1="122" x2="40" y2="146"/><line x1="160" y1="122" x2="160" y2="146"/>
<path d="M96 82 q6 -6 12 0 M120 80 q6 -6 12 0"/></g>
<text x="100" y="176" text-anchor="middle" font-family="Playfair Display" font-size="26" letter-spacing="3" fill="{D}">MASSAGE</text>
</svg></div></div>'''

(H / "massage_highlight.html").write_text(
    f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>'
    f'<div id="strip">{"".join(parts)}</div>{COVER}</body></html>')
print("ok highlight")
