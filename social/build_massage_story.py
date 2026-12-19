"""Story promo Paket Traditional Massage SunaRi (1080x1920), tata letak ala poster spa: foto penuh di atas, judul emas, kotak info.
Run: python3 social/build_massage_story.py && node social/render_massage_story.js  -> social/story-massage/massage.png"""
import pathlib
H = pathlib.Path(__file__).parent
INCL = ["Full body massage", "Minyak pijat", "Handuk bersih", "Teh hangat setelah sesi"]
WA = "0821-8903-3044"; IG = "@sunaribeachresortselayar"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif;color:#F3E6D2}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;margin:30px auto;background:#2A1710}
.photo{position:absolute;left:0;right:0;top:0;height:1180px;background:url(../assets/photos/spa/02-pijat-punggung.jpg) center top/100% auto no-repeat}
.fade{position:absolute;left:0;right:0;top:0;height:1260px;background:linear-gradient(180deg,rgba(42,23,16,.55) 0%,rgba(42,23,16,0) 22%,rgba(42,23,16,0) 52%,rgba(42,23,16,.85) 82%,#2A1710 100%)}
.logo{position:absolute;top:96px;left:0;right:0;text-align:center}.logo img{width:330px}
.pf{font-family:'Playfair Display',serif;font-weight:500}
.gold{background:linear-gradient(180deg,#F0D49A 0%,#D2A55B 55%,#B98A45 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.t{position:absolute;left:0;right:0;top:840px;text-align:center}
.t .k{font-size:26px;letter-spacing:.34em;text-transform:uppercase;color:#D2A55B;font-weight:600}
.t h1{font-size:128px;line-height:1.04;margin-top:22px}
.t h1 i{display:block}
.t p{font-size:36px;margin-top:30px;color:#E8D5BA;letter-spacing:.02em}
.box{position:absolute;left:72px;right:72px;top:1275px;height:210px;border:3px solid #C99A55;border-radius:10px;display:flex}
.box>div{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.box>div+div{border-left:3px solid #C99A55}
.box .a{font-size:30px;letter-spacing:.3em;text-transform:uppercase;color:#E8D5BA}
.box .m{font-size:104px;line-height:1.1}
.box .b{font-size:26px;margin-top:6px;color:#D2A55B;letter-spacing:.16em;text-transform:uppercase;font-weight:600}
.box .hrs{flex-direction:row;gap:26px}
.box .h{font-size:46px;font-weight:600;color:#F3E6D2}
.box .w{font-size:22px;letter-spacing:.24em;color:#D2A55B;font-weight:600;margin-top:4px}
.box .d{font-size:24px;font-style:italic;color:#CDB594;margin-top:10px}
.inc{position:absolute;left:72px;right:72px;top:1522px;text-align:center}
.inc .k{font-size:22px;letter-spacing:.34em;text-transform:uppercase;color:#D2A55B;font-weight:600}
.inc ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:12px 30px;text-align:left;padding:0 60px;margin-top:14px;font-size:27px;color:#F3E6D2}
.inc li::before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:#D2A55B;margin-right:12px;vertical-align:middle;position:relative;top:-3px}
.note{position:absolute;left:0;right:0;top:1680px;text-align:center;font-size:30px;font-weight:600}
.note small{display:block;font-weight:400;font-style:italic;font-size:24px;margin-top:10px;color:#CDB594}
.ft{position:absolute;left:72px;right:72px;bottom:50px;display:flex;justify-content:space-between;align-items:flex-end;font-size:25px;line-height:1.7;color:#D9C3A0}
.ft b{color:#F3E6D2;font-weight:600} .ft .r{text-align:right}
"""
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="s" id="massage"><div class="photo"></div><div class="fade"></div>
<div class="logo"><img src="../assets/logo-sunari-cream.png"></div>
<div class="t"><div class="k">Spa &amp; Wellness · SunaRi</div>
<h1 class="pf gold">Traditional<i>Massage</i></h1><p>Lepas lelah, sambut senja</p></div>
<div class="box"><div class="hrs"><svg width="96" height="96" viewBox="0 0 100 100" fill="none" stroke="#C99A55" stroke-width="3.5" stroke-linecap="round"><circle cx="50" cy="50" r="44"/><path d="M50 22v28l18 12"/></svg><div style="text-align:left"><div class="h">15.00 – 21.00</div><div class="w">WITA</div><div class="d">60–90 menit · full body</div></div></div>
<div><div class="pf gold m">250K</div><div class="b">per orang</div></div></div>
<div class="inc"><div class="k">Termasuk</div><ul>{''.join(f'<li>{x}</li>' for x in INCL)}</ul></div>
<div class="note">Khusus tamu menginap<small>*Reservasi lewat WhatsApp, sebutkan nomor kamar Anda</small></div>
<div class="ft"><div><b>WhatsApp {WA}</b><br>{IG}</div><div class="r">SunaRi Beach Resort Selayar<br>Kepulauan Selayar, Sulawesi Selatan</div></div>
</div></body></html>'''
(H / "massage.html").write_text(html); print("ok")
