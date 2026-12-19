"""Katalog WhatsApp Business Traditional Massage, gaya anotasi (5 slide, 1080x1080). Hanya font SunaRi:
Playfair Display (judul, catatan italic) + Montserrat. Foto grading SunaRi, palet Sunset Beach, logo berwarna versi latar gelap.
Slide 5 = slide detail paket dari build_massage_wa.py (disalin oleh render).
Run: python3 social/build_massage_wa.py && python3 social/build_massage_wa_anotasi.py && node social/render_massage_wa_anotasi.js
-> social/massage-wa-anotasi/*.png"""
import pathlib
from build_massage_story import WA
H = pathlib.Path(__file__).parent
CREAM, CORAL, GOLD, DEEP = "#FBF4EC", "#FF8A5C", "#FDB15D", "#5A3E31"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">'
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{CREAM}}}
.t{{width:1080px;height:1080px;position:relative;overflow:hidden;margin:30px auto;background-color:#1E100A;background-repeat:no-repeat;background-size:100% auto}}
.sh{{position:absolute;inset:0}}
.lg{{position:absolute;left:52px;top:42px;width:210px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.no{{position:absolute;right:56px;top:58px;font-size:17px;font-weight:500;letter-spacing:.32em;text-shadow:0 2px 6px rgba(0,0,0,.5)}}
.hw{{position:absolute;font-family:'Playfair Display',serif;font-style:italic;font-size:34px;line-height:1.1;color:{CREAM};text-shadow:0 2px 8px rgba(0,0,0,.65)}}
svg.ov{{position:absolute;left:0;top:0;width:1080px;height:1080px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.55))}}
.bt{{position:absolute;left:56px;right:56px;bottom:52px}}
.bt .k{{font-size:16px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD}}}
.bt h2{{font-family:'Playfair Display',serif;font-weight:400;font-size:60px;line-height:1.05;margin-top:8px}} .bt h2 i{{color:{GOLD}}}
.bt p{{font-size:22px;line-height:1.55;margin-top:14px;max-width:900px;color:#F3E6D2}}
.bt ul{{list-style:none;display:flex;gap:28px;margin-top:18px;font-size:20px;font-weight:500}}
.bt li::before{{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:10px;position:relative;top:-2px;background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
/* sampul */
.hl{{position:absolute;left:56px;top:150px;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.hl h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:70px;line-height:1}}
.hl h2{{font-weight:300;font-size:42px;margin-top:6px}}
.row{{position:absolute;left:30px;right:30px;top:884px;display:grid;grid-template-columns:repeat(5,1fr)}}
.row>div{{display:flex;align-items:center;justify-content:center;gap:9px;padding:0 4px;font-size:13.5px;font-weight:500;letter-spacing:.05em;white-space:nowrap;text-transform:uppercase;line-height:1.35}}
.row>div+div{{border-left:1px solid rgba(251,244,236,.35)}}
.cta{{position:absolute;left:52px;right:52px;bottom:34px;display:flex;align-items:center;justify-content:space-between}}
.cta .tag{{font-family:'Playfair Display',serif;font-style:italic;font-size:34px;position:relative}}
.cta .tag::after{{content:"";position:absolute;left:2px;right:6px;bottom:-8px;height:4px;border-radius:3px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.cta .r{{display:flex;align-items:center;gap:18px}}
.price{{text-align:right;line-height:1}} .price b{{font-family:'Playfair Display',serif;font-weight:400;font-size:48px;color:{GOLD}}} .price span{{display:block;font-size:14px;letter-spacing:.12em;text-transform:uppercase;margin-top:4px}}
.btn{{display:flex;align-items:center;gap:10px;background:{CORAL};color:{DEEP};font-weight:600;font-size:22px;padding:14px 24px;border-radius:40px}}
"""
SHADE_BOT = "linear-gradient(180deg,rgba(28,14,7,.55) 0%,rgba(28,14,7,.12) 20%,rgba(28,14,7,0) 32%,rgba(28,14,7,0) 50%,rgba(28,14,7,.55) 64%,rgba(28,14,7,.88) 76%,rgba(28,14,7,.94) 100%)"
SHADE_COVER = "linear-gradient(180deg,rgba(28,14,7,.62) 0%,rgba(28,14,7,.2) 24%,rgba(28,14,7,0) 36%,rgba(28,14,7,0) 66%,rgba(28,14,7,.6) 78%,rgba(28,14,7,.92) 88%,rgba(28,14,7,.95) 100%)"
ARW = f'fill="none" stroke="{GOLD}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
def arrow(d, tip, h1, h2):
    x, y = tip
    return f'<path d="{d}" {ARW}/><path d="M{x} {y} l {h1[0]} {h1[1]} M{x} {y} l {h2[0]} {h2[1]}" {ARW}/>'
def ic(path, w=36):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 40 40" fill="none" stroke="{CREAM}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
ICONS = [
 (ic('<circle cx="20" cy="21" r="14"/><path d="M20 12v9l6 4"/><path d="M16 4h8"/>'), "Durasi<br>60–90 menit"),
 (ic('<path d="M8 25a12 12 0 0 1 24 0"/><path d="M3 25h34M9 30h22M14 35h12"/><path d="M20 5v4M8 11l3 3M32 11l-3 3"/>'), "Jam layanan<br>15.00–21.00"),
 (ic('<circle cx="9" cy="18" r="4"/><path d="M14 20c6-3 13-3 22 0"/><path d="M3 26h34"/><path d="M6 26v6M34 26v6"/>'), "Full body<br>massage"),
 (ic('<path d="M7 18h22v6a9 9 0 0 1-9 9h-4a9 9 0 0 1-9-9z"/><path d="M29 20h3a4 4 0 0 1 0 8h-4"/><path d="M5 36h26"/><path d="M14 6c-2 2 2 4 0 7M20 5c-2 2 2 4 0 7"/>'), "Termasuk<br>teh hangat"),
 (ic('<circle cx="13" cy="20" r="7"/><path d="M20 20h16M31 20v6M36 20v4"/><circle cx="13" cy="20" r="2.5"/>'), "Khusus tamu<br>menginap"),
]
PHONE = f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{DEEP}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
def photo(img, py):
    return f'background-image:url(../assets/photos/graded/spa__{img});background-position:0 {py}%'

S = []
# 01 sampul
S.append(f'''<div class="t" id="wa-anotasi-01" style="{photo("02-pijat-punggung.jpg", 30)}"><div class="sh" style="background:{SHADE_COVER}"></div>
<svg class="ov" viewBox="0 0 1080 1080">{arrow("M712 300 C 712 370, 690 430, 660 484", (660, 484), (20, -10), (1, -22))}
{arrow("M150 412 C 168 446, 196 468, 228 482", (228, 482), (-20, -10), (-21, 7))}
<path d="M440 606 l -18 -10 M444 624 l -22 2 M452 640 l -14 14" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/></svg>
<img class="lg" src="../assets/logo-sunari-color-dark.png" alt=""><div class="no">01 / 05</div>
<div class="hl"><h1>Lelah seharian?</h1><h2>saatnya dimanjakan</h2></div>
<div class="hw" style="left:632px;top:222px">Tekanan sesuai<br>keinginan</div>
<div class="hw" style="left:46px;top:332px">Pikiran<br>lebih tenang</div>
<div class="row">{"".join(f"<div>{i}<span>{t}</span></div>" for i, t in ICONS)}</div>
<div class="cta"><div class="tag">Lepas lelah, sambut senja</div>
<div class="r"><div class="price"><b>250K</b><span>per orang</span></div><div class="btn">{PHONE}{WA}</div></div></div></div>''')

# 02-04 penjelasan: (no, foto, posisi y %, judul, teks, poin, catatan [(teks, x, y)], panah svg)
DET = [
 ("02", "04-pijat-kepala.jpg", 53, 'Kepala &amp; <i>wajah</i>',
  "Pijatan lembut di kulit kepala, pelipis, dan wajah membantu pikiran lebih tenang setelah hari yang panjang.",
  ["Kulit kepala &amp; pelipis", "Wajah &amp; dahi", "Gerakan perlahan"],
  [("Sentuhan lembut<br>di pelipis", 560, 150), ("Kulit kepala<br>lebih rileks", 60, 170)],
  arrow("M690 236 C 690 300, 660 340, 612 372", (612, 372), (22, -4), (8, -20)) + arrow("M150 256 C 160 320, 190 380, 232 420", (232, 420), (-20, -8), (-14, 16))),
 ("03", "05-pijat-tangan.jpg", 0, 'Tangan &amp; <i>lengan</i>',
  "Telapak tangan, jari, dan lengan dipijat dengan minyak untuk meredakan pegal setelah mendayung kayak atau berenang.",
  ["Telapak &amp; jari", "Pergelangan", "Lengan"],
  [("Minyak pijat<br>di setiap gerakan", 70, 150), ("Lengan terasa<br>lebih ringan", 70, 400)],
  arrow("M330 200 C 420 200, 520 240, 588 300", (588, 300), (-22, -4), (-8, -21)) + arrow("M300 470 C 380 500, 440 540, 486 590", (486, 590), (-21, -6), (-4, -22))),
 ("04", "03-pijat-kaki.jpg", 20, 'Telapak <i>kaki</i>',
  "Seharian berjalan di pasir pantai, kaki pantas dimanjakan. Pijatan di telapak kaki membuat langkah terasa ringan kembali.",
  ["Telapak &amp; tumit", "Jari kaki", "Tekanan sesuai keinginan"],
  [("Setelah seharian<br>di pasir pantai", 60, 150), ("Langkah terasa<br>ringan kembali", 760, 300)],
  arrow("M300 230 C 360 280, 400 330, 430 380", (430, 380), (-20, -10), (-1, -22)) + arrow("M830 400 C 800 450, 770 480, 730 500", (730, 500), (21, -3), (7, -20))),
]
for no, img, py, title, text, pts, notes, arrows in DET:
    S.append(f'''<div class="t" id="wa-anotasi-{no}" style="{photo(img, py)}"><div class="sh" style="background:{SHADE_BOT}"></div>
<svg class="ov" viewBox="0 0 1080 1080">{arrows}</svg>
<img class="lg" src="../assets/logo-sunari-color-dark.png" alt=""><div class="no">{no} / 05</div>
{"".join(f'<div class="hw" style="left:{x}px;top:{y}px">{t}</div>' for t, x, y in notes)}
<div class="bt"><div class="k">Traditional Massage</div><h2>{title}</h2><p>{text}</p><ul>{"".join(f"<li>{p}</li>" for p in pts)}</ul></div></div>''')
(H / "massage_wa_anotasi.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print("ok anotasi")
