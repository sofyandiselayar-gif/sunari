"""Story Instagram Traditional Massage, gaya anotasi (5 frame, 1080x1920), TANPA harga.
Turunan katalog WA gaya anotasi (build_massage_wa_anotasi.py): font SunaRi saja (Playfair Display + Montserrat),
foto grading SunaRi, palet Sunset Beach, logo berwarna versi latar gelap.
Konten penting dijaga di antara y 250 dan 1670 (area aman UI Story).
Run: python3 social/build_massage_story_anotasi.py && node social/render_massage_story_anotasi.js
-> social/story-massage-anotasi/*.png"""
import pathlib
from build_massage_story import WA, IG, INCL
H = pathlib.Path(__file__).parent
CREAM, CORAL, GOLD, DEEP, SAND = "#FBF4EC", "#FF8A5C", "#FDB15D", "#5A3E31", "#E6C89B"
BG = "#1E100A"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">'
FADE = "linear-gradient(180deg,transparent 0%,rgba(0,0,0,.35) 4%,rgba(0,0,0,.8) 9%,#000 15%,#000 82%,rgba(0,0,0,.7) 89%,rgba(0,0,0,.3) 95%,transparent 100%)"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{CREAM}}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden;margin:30px auto;background:{BG}}}
.ph{{position:absolute;left:0;width:1080px;background-repeat:no-repeat;background-size:100% 100%;-webkit-mask-image:{FADE};mask-image:{FADE}}}
.sh{{position:absolute;inset:0}}
.lg{{position:absolute;left:56px;top:230px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.hw{{position:absolute;font-family:'Playfair Display',serif;font-style:italic;font-size:40px;line-height:1.1;color:{CREAM};text-shadow:0 2px 8px rgba(0,0,0,.65)}}
svg.ov{{position:absolute;left:0;top:0;width:1080px;height:1920px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.55))}}
.bt{{position:absolute;left:60px;right:60px;top:1390px}}
.bt .k{{font-size:19px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD}}}
.bt h2{{font-family:'Playfair Display',serif;font-weight:400;font-size:80px;line-height:1.05;margin-top:10px}} .bt h2 i{{color:{GOLD}}}
.bt p{{font-size:27px;line-height:1.55;margin-top:18px;color:#F3E6D2}}
.bt ul{{list-style:none;display:flex;flex-wrap:wrap;gap:12px 34px;margin-top:22px;font-size:24px;font-weight:500}}
.bt li::before{{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:12px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
/* sampul */
.hl{{position:absolute;left:60px;top:370px;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.hl h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:92px;line-height:1}}
.hl h2{{font-weight:300;font-size:52px;margin-top:8px}}
.row{{position:absolute;left:24px;right:24px;top:1400px;display:grid;grid-template-columns:repeat(5,1fr)}}
.row>div{{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;font-size:15.5px;font-weight:500;letter-spacing:.05em;text-transform:uppercase;line-height:1.4;white-space:nowrap}}
.row>div+div{{border-left:1px solid rgba(251,244,236,.3)}}
.cta{{position:absolute;left:0;right:0;top:1545px;display:flex;flex-direction:column;align-items:center;gap:28px}}
.tag{{font-family:'Playfair Display',serif;font-style:italic;font-size:44px;position:relative}}
.tag::after{{content:"";position:absolute;left:4px;right:8px;bottom:-10px;height:4px;border-radius:3px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.btn{{display:inline-flex;align-items:center;gap:12px;background:{CORAL};color:{DEEP};font-weight:600;font-size:28px;padding:18px 34px;border-radius:50px}}
/* detail */
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 45% at 50% 0%,rgba(253,177,93,.22),transparent 70%),radial-gradient(ellipse 70% 40% at 50% 100%,rgba(255,138,92,.18),transparent 70%)}}
.dt{{position:absolute;left:70px;right:70px;top:270px;text-align:center}}
.dt .lg2{{width:300px}}
.dt .k{{font-size:19px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD};margin-top:60px}}
.dt h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:112px;line-height:1.02;margin-top:14px}} .dt h1 i{{color:{GOLD}}}
.dt .sub{{font-size:28px;line-height:1.5;color:#F3E6D2;margin-top:22px}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);margin-top:70px;border:1px solid rgba(230,200,155,.45);border-radius:26px;background:rgba(251,244,236,.05)}}
.cards>div{{padding:36px 10px}} .cards>div+div{{border-left:1px solid rgba(230,200,155,.35)}}
.cards small{{display:block;font-size:17px;letter-spacing:.24em;text-transform:uppercase;color:{SAND}}}
.cards b{{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:44px;margin-top:12px;color:{GOLD}}}
.cards span{{display:block;font-size:21px;margin-top:6px;color:#F3E6D2}}
.inc{{margin-top:76px}} .inc .k{{margin-top:0}}
.inc ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:20px 30px;margin-top:30px;text-align:left;font-size:27px;font-weight:500;padding-left:80px}}
.inc li::before{{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:14px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
.sun{{margin:70px auto 0;display:flex;align-items:center;justify-content:center;gap:18px}} .sun i{{display:block;width:150px;height:1px;background:rgba(230,200,155,.6)}}
.note{{font-family:'Playfair Display',serif;font-style:italic;font-size:40px;margin-top:44px}}
.dt .btn{{margin-top:40px}}
.ig{{font-size:21px;letter-spacing:.08em;color:{SAND};margin-top:24px}}
"""
ARW = f'fill="none" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"'
def arrow(d, tip, h1, h2):
    x, y = tip
    return f'<path d="{d}" {ARW}/><path d="M{x} {y} l {h1[0]} {h1[1]} M{x} {y} l {h2[0]} {h2[1]}" {ARW}/>'
def ic(path, w=44):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 40 40" fill="none" stroke="{CREAM}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
ICONS = [
 (ic('<circle cx="20" cy="21" r="14"/><path d="M20 12v9l6 4"/><path d="M16 4h8"/>'), "Durasi<br>60–90 menit"),
 (ic('<path d="M8 25a12 12 0 0 1 24 0"/><path d="M3 25h34M9 30h22M14 35h12"/><path d="M20 5v4M8 11l3 3M32 11l-3 3"/>'), "Jam layanan<br>15.00–21.00"),
 (ic('<circle cx="9" cy="18" r="4"/><path d="M14 20c6-3 13-3 22 0"/><path d="M3 26h34"/><path d="M6 26v6M34 26v6"/>'), "Full body<br>massage"),
 (ic('<path d="M7 18h22v6a9 9 0 0 1-9 9h-4a9 9 0 0 1-9-9z"/><path d="M29 20h3a4 4 0 0 1 0 8h-4"/><path d="M5 36h26"/><path d="M14 6c-2 2 2 4 0 7M20 5c-2 2 2 4 0 7"/>'), "Termasuk<br>teh hangat"),
 (ic('<circle cx="13" cy="20" r="7"/><path d="M20 20h16M31 20v6M36 20v4"/><circle cx="13" cy="20" r="2.5"/>'), "Khusus tamu<br>menginap"),
]
PHONE = f'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{DEEP}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
LOGO = '<img class="lg" src="../assets/logo-sunari-color-dark.png" alt="">'
def photo(img, top, h):
    return f'<div class="ph" style="top:{top}px;height:{h}px;background-image:url(../assets/photos/graded/spa__{img})"></div>'
SHADE = ("linear-gradient(180deg,rgba(28,14,7,.55) 0%,rgba(28,14,7,.25) 16%,rgba(28,14,7,0) 26%,rgba(28,14,7,0) 56%,"
         "rgba(28,14,7,.55) 66%,rgba(28,14,7,.9) 74%,rgba(28,14,7,.95) 100%)")

S = []
# 01 sampul: foto punggung 1080x1350 mulai y 250; koordinat catatan = koordinat WA + 331
DY = 331
S.append(f'''<div class="s" id="story-anotasi-01">{photo("02-pijat-punggung.jpg", 250, 1350)}<div class="sh" style="background:{SHADE}"></div>
<svg class="ov" viewBox="0 0 1080 1920"><g transform="translate(0 {DY})">{arrow("M712 300 C 712 370, 690 430, 660 484", (660, 484), (20, -10), (1, -22))}
{arrow("M150 412 C 168 446, 196 468, 228 482", (228, 482), (-20, -10), (-21, 7))}
<path d="M440 606 l -18 -10 M444 624 l -22 2 M452 640 l -14 14" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/></g></svg>
{LOGO}
<div class="hl"><h1>Lelah seharian?</h1><h2>saatnya dimanjakan</h2></div>
<div class="hw" style="left:612px;top:{222 + DY - 10}px">Tekanan sesuai<br>keinginan</div>
<div class="hw" style="left:46px;top:{332 + DY - 10}px">Pikiran<br>lebih tenang</div>
<div class="row">{"".join(f"<div>{i}<span>{t}</span></div>" for i, t in ICONS)}</div>
<div class="cta"><div class="tag">Lepas lelah, sambut senja</div><div class="btn">{PHONE}Reservasi {WA}</div></div></div>''')

# 02-04: (no, foto, top foto, tinggi foto, geser dari koordinat WA, judul, teks, poin, catatan, panah)
DET = [
 ("02", "04-pijat-kepala.jpg", 0, 1785, 374, 'Kepala &amp; <i>wajah</i>',
  "Pijatan lembut di kulit kepala, pelipis, dan wajah membantu pikiran lebih tenang setelah hari yang panjang.",
  ["Kulit kepala &amp; pelipis", "Wajah &amp; dahi", "Gerakan perlahan"],
  [("Sentuhan lembut<br>di pelipis", 560, 150), ("Kulit kepala<br>lebih rileks", 60, 170)],
  arrow("M690 236 C 690 300, 660 340, 612 372", (612, 372), (22, -4), (8, -20)) + arrow("M150 256 C 160 320, 190 380, 232 420", (232, 420), (-20, -8), (-14, 16))),
 ("03", "05-pijat-tangan.jpg", 250, 1620, 250, 'Tangan &amp; <i>lengan</i>',
  "Telapak tangan, jari, dan lengan dipijat dengan minyak untuk meredakan pegal setelah mendayung kayak atau berenang.",
  ["Telapak &amp; jari", "Pergelangan", "Lengan"],
  [("Minyak pijat<br>di setiap gerakan", 70, 150), ("Lengan terasa<br>lebih ringan", 70, 400)],
  arrow("M360 205 C 440 205, 530 245, 588 300", (588, 300), (-22, -4), (-8, -21)) + arrow("M300 480 C 380 505, 440 540, 486 590", (486, 590), (-21, -6), (-4, -22))),
 ("04", "03-pijat-kaki.jpg", 300, 1620, 408, 'Telapak <i>kaki</i>',
  "Seharian berjalan di pasir pantai, kaki pantas dimanjakan. Pijatan di telapak kaki membuat langkah terasa ringan kembali.",
  ["Telapak &amp; tumit", "Jari kaki", "Tekanan sesuai keinginan"],
  [("Setelah seharian<br>di pasir pantai", 60, 130), ("Langkah terasa<br>ringan kembali", 740, 290)],
  arrow("M300 225 C 360 280, 400 330, 430 380", (430, 380), (-20, -10), (-1, -22)) + arrow("M830 400 C 800 450, 770 480, 730 500", (730, 500), (21, -3), (7, -20))),
]
for no, img, top, h, dy, title, text, pts, notes, arrows in DET:
    S.append(f'''<div class="s" id="story-anotasi-{no}">{photo(img, top, h)}<div class="sh" style="background:{SHADE}"></div>
<svg class="ov" viewBox="0 0 1080 1920"><g transform="translate(0 {dy})">{arrows}</g></svg>
{LOGO}
{"".join(f'<div class="hw" style="left:{x}px;top:{y + dy}px">{t}</div>' for t, x, y in notes)}
<div class="bt"><div class="k">Traditional Massage</div><h2>{title}</h2><p>{text}</p><ul>{"".join(f"<li>{p}</li>" for p in pts)}</ul></div></div>''')

# 05 detail paket, tanpa harga
SUN = f'<svg width="44" height="26" viewBox="0 0 44 26"><path d="M6 22a16 16 0 0 1 32 0" fill="none" stroke="{GOLD}" stroke-width="2"/><path d="M22 2v5M8 8l3 3M36 8l-3 3" stroke="{GOLD}" stroke-width="2" stroke-linecap="round"/><path d="M2 24h40" stroke="{CORAL}" stroke-width="2" stroke-linecap="round"/></svg>'
S.append(f'''<div class="s" id="story-anotasi-05"><div class="glow"></div><div class="dt">
<img class="lg2" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="k">Spa &amp; Wellness</div><h1>Traditional<br><i>Massage</i></h1>
<div class="sub">Pijat tradisional seluruh tubuh untuk melepas lelah<br>setelah seharian di pantai.</div>
<div class="cards"><div><small>Jam layanan</small><b>15.00–21.00</b><span>WITA</span></div>
<div><small>Durasi</small><b>60–90</b><span>menit</span></div><div><small>Layanan</small><b>Full body</b><span>massage</span></div></div>
<div class="inc"><div class="k">Termasuk</div><ul>{"".join(f"<li>{i}</li>" for i in INCL)}</ul></div>
<div class="sun"><i></i>{SUN}<i></i></div>
<div class="note">Khusus tamu menginap</div>
<div class="btn">{PHONE}Reservasi {WA}</div>
<div class="ig">{IG}</div></div></div>''')
(H / "massage_story_anotasi.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print("ok story anotasi")
