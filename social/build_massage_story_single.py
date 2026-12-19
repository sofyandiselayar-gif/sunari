"""Story Instagram Traditional Massage, 1 gambar lengkap (1080x1920), dengan harga 250K per orang.
Gaya anotasi SunaRi (Playfair Display + Montserrat), foto grading SunaRi, logo berwarna versi latar gelap.
Konten penting di antara y 250 dan 1670 (area aman UI Story).
Run: python3 social/build_massage_story_single.py && node social/render_massage_story_single.js
-> social/story-massage-anotasi/story-massage-lengkap.png"""
import pathlib
from build_massage_story_anotasi import (WA, CREAM, CORAL, GOLD, DEEP, SAND, BG, FONTS, FADE, SHADE, ICONS, PHONE, arrow)
H = pathlib.Path(__file__).parent
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{CREAM}}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden;margin:30px auto;background:{BG}}}
.ph{{position:absolute;left:0;top:120px;width:1080px;height:1350px;background:url(../assets/photos/graded/spa__02-pijat-punggung.jpg) 0 0/100% 100% no-repeat;-webkit-mask-image:{FADE};mask-image:{FADE}}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,14,7,.55) 0%,rgba(28,14,7,.2) 15%,rgba(28,14,7,0) 25%,rgba(28,14,7,0) 42%,rgba(28,14,7,.6) 50%,rgba(28,14,7,.9) 56%,rgba(28,14,7,.96) 100%)}}
.lg{{position:absolute;left:56px;top:230px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.hl{{position:absolute;left:60px;top:345px;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.hl h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:88px;line-height:1}}
.hl h2{{font-weight:300;font-size:48px;margin-top:8px}}
.hl .k{{font-size:18px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD};margin-top:22px}}
.hw{{position:absolute;font-family:'Playfair Display',serif;font-style:italic;font-size:38px;line-height:1.1;text-shadow:0 2px 8px rgba(0,0,0,.65)}}
svg.ov{{position:absolute;left:0;top:0;width:1080px;height:1920px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.55))}}
.area{{position:absolute;left:0;right:0;top:985px;text-align:center}}
.kk{{font-size:18px;font-weight:500;letter-spacing:.4em;text-transform:uppercase;color:{GOLD}}}
.circ{{display:flex;justify-content:center;gap:56px;margin-top:26px}}
.circ>div{{width:236px;text-align:center}}
.circ .c{{width:206px;height:206px;margin:0 auto;border-radius:50%;border:3px solid {GOLD};background-repeat:no-repeat;background-size:cover;box-shadow:0 6px 20px rgba(0,0,0,.45)}}
.circ b{{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:31px;margin-top:16px;white-space:nowrap}} .circ b i{{color:{GOLD}}}
.circ span{{display:block;font-size:18px;color:#F3E6D2;margin-top:4px}}
.row{{position:absolute;left:60px;right:60px;top:1395px;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid rgba(230,200,155,.35);border-bottom:1px solid rgba(230,200,155,.35);padding:22px 0}}
.row>div{{display:flex;align-items:center;justify-content:center;gap:14px;font-size:17px;font-weight:500;letter-spacing:.05em;text-transform:uppercase;line-height:1.4;white-space:nowrap}}
.row>div+div{{border-left:1px solid rgba(230,200,155,.35)}}
.inc{{position:absolute;left:0;right:0;top:1522px;text-align:center;font-size:21px;color:#F3E6D2}} .inc b{{color:{GOLD};font-weight:500;letter-spacing:.3em;text-transform:uppercase;font-size:16px;margin-right:12px}}
.cta{{position:absolute;left:60px;right:60px;top:1584px;display:flex;align-items:center;justify-content:space-between}}
.price{{line-height:1}} .price b{{display:block;font-family:'Playfair Display',serif;font-weight:400;font-size:72px;color:{GOLD}}} .price span{{display:block;font-size:17px;letter-spacing:.14em;text-transform:uppercase;margin-top:8px}}
.tag{{font-family:'Playfair Display',serif;font-style:italic;font-size:38px;position:relative}}
.tag::after{{content:"";position:absolute;left:3px;right:6px;bottom:-9px;height:4px;border-radius:3px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.btn{{display:inline-flex;align-items:center;gap:12px;background:{CORAL};color:{DEEP};font-weight:600;font-size:26px;padding:16px 30px;border-radius:50px}}
"""
DY = 201  # koordinat catatan WA (foto pos 30%) + 81 + top foto 120
AREAS = [("04-pijat-kepala.jpg", "50% 52%", 'Kepala &amp; <i>wajah</i>', "pelipis · kulit kepala"),
         ("05-pijat-tangan.jpg", "75% 45%", 'Tangan &amp; <i>lengan</i>', "telapak · jari · lengan"),
         ("03-pijat-kaki.jpg", "50% 45%", 'Telapak <i>kaki</i>', "telapak · tumit · jari")]
html = f'''<div class="s" id="story-massage-lengkap"><div class="ph"></div><div class="sh"></div>
<svg class="ov" viewBox="0 0 1080 1920"><g transform="translate(0 {DY})">{arrow("M150 452 C 168 476, 196 488, 228 492", (228, 492), (-20, -10), (-21, 7))}
<path d="M440 606 l -18 -10 M444 624 l -22 2 M452 640 l -14 14" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/></g>{arrow("M760 640 C 762 680, 730 702, 672 712", (672, 712), (20, -11), (14, 16))}</svg>
<img class="lg" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="hl"><h1>Lelah seharian?</h1><h2>saatnya dimanjakan</h2><div class="k">Traditional Massage</div></div>
<div class="hw" style="left:640px;top:548px">Tekanan sesuai<br>keinginan</div>
<div class="hw" style="left:46px;top:{372 + DY - 10}px">Pikiran<br>lebih tenang</div>
<div class="area"><div class="kk">Area pijat</div><div class="circ">{"".join(f'<div><div class="c" style="background-image:url(../assets/photos/graded/spa__{img});background-position:{pos}"></div><b>{t}</b><span>{sub}</span></div>' for img, pos, t, sub in AREAS)}</div></div>
<div class="row">{"".join(f"<div>{i}<span>{t}</span></div>" for i, t in ICONS[:3])}</div>
<div class="inc"><b>Termasuk</b>minyak pijat · handuk bersih · teh hangat setelah sesi</div>
<div class="cta"><div class="price"><b>250K</b><span>per orang · khusus tamu menginap</span></div><div class="btn">{PHONE}Reservasi {WA}</div></div></div>'''
(H / "massage_story_single.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
print("ok story lengkap")
