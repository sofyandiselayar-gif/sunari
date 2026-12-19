"""Story promo Traditional Massage versi 2 (1080x1920): foto dalam bingkai lengkung (arch) emas, info dalam tiga kolom.
Isi sama dengan versi 1 (build_massage_story.py). Run: python3 social/build_massage_story_v2.py && node social/render_massage_story.js"""
import pathlib
from build_massage_story import INCL, WA, IG, FONTS
H = pathlib.Path(__file__).parent
GOLD = "#D2A55B"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif;color:#F3E6D2}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin:30px auto;
  background:radial-gradient(ellipse 70% 45% at 50% 30%,#4A2A1B 0%,#2A1710 60%,#1C0F0A 100%)}
.bk{position:absolute;border-radius:50%;filter:blur(18px);background:radial-gradient(circle,rgba(240,200,130,.55),rgba(240,200,130,0) 70%)}
.pf{font-family:'Playfair Display',serif;font-weight:400}
.gold{background:linear-gradient(180deg,#F3DAA4 0%,#D6A95E 55%,#B5843F 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.caps{text-transform:uppercase;font-weight:600;letter-spacing:.34em;color:#D2A55B}
.logo{position:absolute;top:78px;left:0;right:0;text-align:center}.logo img{width:250px}
.arch{position:absolute;left:190px;top:250px;width:700px;height:700px;border-radius:350px 350px 0 0;overflow:hidden;
  background:url(../assets/photos/spa/02-pijat-punggung.jpg) 60% 40%/cover}
.arch::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,15,10,0) 62%,rgba(28,15,10,.55) 100%)}
.ring{position:absolute;left:172px;top:232px;width:736px;height:736px;border-radius:368px 368px 0 0;border:2px solid #C99A55;border-bottom:none}
.base{position:absolute;left:150px;right:150px;top:966px;height:2px;background:linear-gradient(90deg,rgba(201,154,85,0),#C99A55 18%,#C99A55 82%,rgba(201,154,85,0))}
.t{position:absolute;left:0;right:0;top:1000px;text-align:center}
.t .k{font-size:22px}
.t h1{font-size:110px;line-height:1.02;margin-top:14px}
.t h1 i{display:block;font-style:italic}
.t p{font-family:'Playfair Display',serif;font-style:italic;font-size:36px;color:#E8D5BA;margin-top:16px}
.row{position:absolute;left:72px;right:72px;top:1376px;height:170px;display:grid;grid-template-columns:1fr 1fr 1fr;
  border-top:2px solid #C99A55;border-bottom:2px solid #C99A55}
.row>div{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.row>div+div{border-left:1px solid rgba(201,154,85,.6)}
.row .k{font-size:19px}
.row .v{font-size:40px;font-weight:600;margin-top:12px;color:#F3E6D2;white-space:nowrap}
.row .u{font-size:21px;margin-top:6px;color:#CDB594}
.row .p{font-family:'Playfair Display',serif;font-size:70px;line-height:1;margin-top:6px}
.inc{position:absolute;left:72px;right:72px;top:1584px;text-align:center}
.inc .k{font-size:20px}
.inc p{font-size:26px;margin-top:14px;line-height:1.55;color:#F3E6D2}
.inc p b{color:#D2A55B;font-weight:400;margin:0 14px}
.note{position:absolute;left:0;right:0;top:1724px;text-align:center;font-size:24px;line-height:1.6;color:#CDB594;font-style:italic}
.note b{display:block;font-style:normal;font-weight:600;color:#F3E6D2}
.ft{position:absolute;left:72px;right:72px;bottom:50px;display:flex;justify-content:center;gap:56px;font-size:25px;color:#E8D5BA;align-items:center}
.ft span{display:flex;align-items:center;gap:12px}
"""
PHONE = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
INSTA = f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="1.7"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.6" cy="6.4" r="1" fill="{GOLD}" stroke="none"/></svg>'
bokeh = "".join(f'<div class="bk" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;opacity:{o}"></div>'
                for x, y, d, o in [(40, 300, 120, .5), (930, 210, 90, .45), (960, 560, 140, .35), (20, 760, 80, .35), (880, 880, 70, .3)])
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="s" id="massage-v2">{bokeh}
<div class="logo"><img src="../assets/logo-sunari-cream.png"></div>
<div class="ring"></div><div class="arch"></div><div class="base"></div>
<div class="t"><div class="caps k">Spa &amp; Wellness</div>
<h1 class="pf gold">Traditional<i>Massage</i></h1><p>Lepas lelah, sambut senja</p></div>
<div class="row">
 <div><div class="caps k">Jam layanan</div><div class="v">15.00–21.00</div><div class="u">WITA</div></div>
 <div><div class="caps k">Durasi</div><div class="v">60–90 menit</div><div class="u">full body</div></div>
 <div><div class="caps k">Harga</div><div class="p gold">250K</div><div class="u">per orang</div></div>
</div>
<div class="inc"><div class="caps k">Termasuk</div><p>{"<b>◆</b>".join(INCL[:2])}<br>{"<b>◆</b>".join(INCL[2:])}</p></div>
<div class="note"><b>Khusus tamu menginap</b>Reservasi via WhatsApp, sebutkan nomor kamar Anda.</div>
<div class="ft"><span>{PHONE}{WA}</span><span>{INSTA}{IG}</span></div>
</div></body></html>'''
(H / "massage-v2.html").write_text(html); print("ok v2")
