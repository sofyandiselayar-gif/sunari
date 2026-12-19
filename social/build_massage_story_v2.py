"""Story promo Traditional Massage versi 2 (1080x1920), palet SunaRi "Sunset Beach":
foto penuh tanpa bingkai (grading SunaRi: grade_massage.py) yang memudar ke Shell Cream, logo berwarna di kotak Shell Cream, kartu info Sandy Shore, aksen Coral Glow, teks Driftwood Deep.
Isi sama dengan versi 1 (build_massage_story.py). Run: python3 social/build_massage_story_v2.py && node social/render_massage_story.js"""
import pathlib
from build_massage_story import INCL, WA, IG, FONTS
H = pathlib.Path(__file__).parent
CREAM, SAND, CORAL, GOLD, DRIFT, DEEP = "#FBF4EC", "#E6C89B", "#FF8A5C", "#FDB15D", "#A67C64", "#5A3E31"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{DEEP}}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden;margin:30px auto;background:{CREAM}}}
.photo{{position:absolute;left:0;right:0;top:0;height:950px;background:url(../assets/photos/graded/spa__02-pijat-punggung.jpg) 60% 38%/cover;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 60%,transparent 100%);mask-image:linear-gradient(180deg,#000 0%,#000 60%,transparent 100%)}}
.logo{{position:absolute;top:78px;left:50%;transform:translateX(-50%);background:rgba(251,244,236,.96);border-radius:34px;padding:16px 34px 12px;box-shadow:0 14px 36px rgba(40,20,10,.28)}}.logo img{{width:310px;display:block}}
.pf{{font-family:'Playfair Display',serif;font-weight:400}}
.caps{{font-weight:500;text-transform:uppercase;letter-spacing:.4em;color:{DRIFT}}}
.t{{position:absolute;left:0;right:0;top:930px;text-align:center}}
.t .k{{font-size:22px;color:{DEEP}}}
.t h1{{font-size:112px;line-height:1.02;margin-top:16px;color:{DEEP}}}
.t h1 i{{display:block;color:{DRIFT}}}
.t p{{font-family:'Playfair Display',serif;font-style:italic;font-size:36px;margin-top:14px}}
.sun{{position:absolute;left:0;right:0;top:1296px;display:flex;align-items:center;justify-content:center;gap:18px}}
.sun i{{width:130px;height:2px;background:{DRIFT};opacity:.45}}
.card{{position:absolute;left:72px;right:72px;top:1346px;height:190px;background:{SAND};border-radius:28px;display:grid;grid-template-columns:1fr 1fr 1.05fr;overflow:hidden}}
.card>div{{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:34px;text-align:center}}
.card>div+div{{border-left:2px solid rgba(90,62,49,.18)}}
.card .k{{font-size:18px;color:{DEEP};letter-spacing:.3em}}
.card .v{{font-size:40px;font-weight:600;margin-top:10px;white-space:nowrap}}
.card .u{{font-size:21px;margin-top:4px}}
.card .price{{background:{CORAL};border-left:none}}
.card .p{{font-family:'Playfair Display',serif;font-size:66px;line-height:1;margin-top:6px}}
.inc{{position:absolute;left:72px;right:72px;top:1572px;text-align:center}}
.inc .k{{font-size:20px}}
.inc ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px 30px;margin:16px auto 0;width:780px;text-align:left;font-size:27px}}
.inc li::before{{content:"";display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:14px;position:relative;top:-2px;
  background:radial-gradient(circle at 35% 30%,{GOLD},{CORAL} 70%)}}
.note{{position:absolute;left:0;right:0;top:1724px;text-align:center;font-size:24px}}
.note b{{font-weight:600}} .note span{{font-style:italic;color:{DRIFT}}}
.ft{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:center}}
.btn{{display:flex;align-items:center;gap:14px;background:{CORAL};color:{DEEP};font-weight:600;font-size:27px;padding:20px 34px;border-radius:60px}}
.ig{{display:flex;align-items:center;gap:12px;font-size:25px;font-weight:500}}
"""
SUN = f'''<svg viewBox="0 0 200 200" width="40" height="40"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{CORAL}"/></linearGradient>
<mask id="sm"><rect width="200" height="200" fill="white"/><rect y="112" width="200" height="6"/><rect y="128" width="200" height="8"/><rect y="146" width="200" height="10"/><rect y="166" width="200" height="12"/></mask></defs>
<circle cx="100" cy="100" r="96" fill="url(#sg)" mask="url(#sm)"/></svg>'''
PHONE = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{DEEP}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
INSTA = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{DRIFT}" stroke-width="1.9"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.6" cy="6.4" r="1.1" fill="{DRIFT}" stroke="none"/></svg>'
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS.replace("Montserrat:wght@400;500;600;700", "Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400")}<style>{CSS}</style></head><body>
<div class="s" id="massage-v2"><div class="photo"></div>
<div class="logo"><img src="../assets/logo-sunari-color.png"></div>
<div class="t"><div class="caps k">Spa &amp; Wellness</div>
<h1 class="pf">Traditional<i>Massage</i></h1><p>Lepas lelah, sambut senja</p></div>
<div class="sun"><i></i>{SUN}<i></i></div>
<div class="card">
 <div><div class="caps k">Jam layanan</div><div class="v">15.00–21.00</div><div class="u">WITA</div></div>
 <div><div class="caps k">Durasi</div><div class="v">60–90 menit</div><div class="u">full body</div></div>
 <div class="price"><div class="caps k">Harga</div><div class="p">250K</div><div class="u">per orang</div></div>
</div>
<div class="inc"><div class="caps k">Termasuk</div><ul>{"".join(f"<li>{x}</li>" for x in INCL)}</ul></div>
<div class="note"><b>Khusus tamu menginap</b> · <span>sebutkan nomor kamar saat reservasi</span></div>
<div class="ft"><div class="btn">{PHONE}WhatsApp {WA}</div><div class="ig">{INSTA}{IG}</div></div>
</div></body></html>'''
(H / "massage-v2.html").write_text(html); print("ok v2")
