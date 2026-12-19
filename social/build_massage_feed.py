"""Poster Traditional Massage 1080x1350 (feed 4:5 / status WA), tata letak ala poster "anotasi": foto penuh, judul di atas,
catatan tulisan tangan + panah, ilustrasi garis, baris ikon info, CTA. Gaya SunaRi: foto grading SunaRi, palet Sunset Beach,
Playfair + Montserrat (+ Caveat untuk tulisan tangan), logo berwarna versi latar gelap.
Run: python3 social/build_massage_feed.py && node social/render_massage_feed.js -> social/massage-feed/massage-feed.png"""
import pathlib
from build_massage_story import WA
H = pathlib.Path(__file__).parent
CREAM, SAND, CORAL, GOLD, DRIFT, DEEP = "#FBF4EC", "#E6C89B", "#FF8A5C", "#FDB15D", "#A67C64", "#5A3E31"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Montserrat:wght@300;400;500;600&family=Caveat:wght@500;600&display=swap" rel="stylesheet">'
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#bbb;font-family:Montserrat,sans-serif;color:{CREAM}}}
.t{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:30px auto;background:#1E100A url(../assets/photos/graded/spa__02-pijat-punggung.jpg) 0 0/100% 100%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,14,7,.62) 0%,rgba(28,14,7,.25) 22%,rgba(28,14,7,0) 34%,rgba(28,14,7,0) 72%,rgba(28,14,7,.55) 84%,rgba(28,14,7,.9) 93%,rgba(28,14,7,.94) 100%)}}
.lg{{position:absolute;left:58px;top:46px;width:230px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.tr{{position:absolute;right:70px;top:52px;text-align:right;font-family:Caveat,cursive;font-weight:600;font-size:40px;line-height:1.05;color:{CREAM};transform:rotate(-6deg);text-shadow:0 2px 8px rgba(0,0,0,.5)}}
.hl{{position:absolute;left:60px;top:196px;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.hl h1{{font-family:'Playfair Display',serif;font-weight:400;font-size:80px;line-height:1}}
.hl h2{{font-weight:300;font-size:50px;margin-top:6px;letter-spacing:.01em}}
.hl p{{font-size:23px;margin-top:16px;line-height:1.45;color:#F3E6D2}}
.hw{{position:absolute;font-family:Caveat,cursive;font-weight:600;font-size:38px;line-height:1;color:{CREAM};text-shadow:0 2px 8px rgba(0,0,0,.6)}}
svg.ov{{position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:visible}}
.row{{position:absolute;left:36px;right:36px;top:1166px;display:grid;grid-template-columns:repeat(5,1fr)}}
.row>div{{display:flex;align-items:center;justify-content:center;gap:10px;padding:0 6px;font-size:14.5px;font-weight:500;letter-spacing:.05em;white-space:nowrap;text-transform:uppercase;line-height:1.35}}
.row>div+div{{border-left:1px solid rgba(251,244,236,.35)}}
.row svg{{flex:none}}
.cta{{position:absolute;left:58px;right:58px;bottom:40px;display:flex;align-items:center;justify-content:space-between}}
.cta .tag{{font-family:Caveat,cursive;font-weight:600;font-size:40px;position:relative;transform:rotate(-3deg)}}
.cta .tag::after{{content:"";position:absolute;left:4px;right:10px;bottom:-6px;height:4px;border-radius:3px;background:linear-gradient(90deg,{GOLD},{CORAL})}}
.cta .r{{display:flex;align-items:center;gap:20px}}
.price{{text-align:right;line-height:1}} .price b{{font-family:'Playfair Display',serif;font-weight:400;font-size:52px;color:{GOLD}}} .price span{{display:block;font-size:15px;letter-spacing:.12em;text-transform:uppercase;margin-top:4px}}
.btn{{display:flex;align-items:center;gap:10px;background:{CORAL};color:{DEEP};font-weight:600;font-size:23px;padding:15px 26px;border-radius:40px}}
"""
def ic(path, w=40):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 40 40" fill="none" stroke="{CREAM}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
ICONS = [
 (ic('<circle cx="20" cy="21" r="14"/><path d="M20 12v9l6 4"/><path d="M16 4h8"/>'), "Durasi<br>60–90 menit"),
 (ic('<path d="M8 25a12 12 0 0 1 24 0"/><path d="M3 25h34M9 30h22M14 35h12"/><path d="M20 5v4M8 11l3 3M32 11l-3 3"/>'), "Jam layanan<br>15.00–21.00"),
 (ic('<circle cx="9" cy="18" r="4"/><path d="M14 20c6-3 13-3 22 0"/><path d="M3 26h34"/><path d="M6 26v6M34 26v6"/>'), "Full body<br>massage"),
 (ic('<path d="M7 18h22v6a9 9 0 0 1-9 9h-4a9 9 0 0 1-9-9z"/><path d="M29 20h3a4 4 0 0 1 0 8h-4"/><path d="M5 36h26"/><path d="M14 6c-2 2 2 4 0 7M20 5c-2 2 2 4 0 7"/>'), "Termasuk<br>teh hangat"),
 (ic('<circle cx="13" cy="20" r="7"/><path d="M20 20h16M31 20v6M36 20v4"/><circle cx="13" cy="20" r="2.5"/>'), "Khusus tamu<br>menginap"),
]
PHONE = f'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{DEEP}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
# panah & ilustrasi garis (koordinat poster)
ARW = f'fill="none" stroke="{GOLD}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
LINE = f'fill="none" stroke="{CREAM}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
OV = f'''<svg class="ov" viewBox="0 0 1080 1350" style="filter:drop-shadow(0 2px 4px rgba(0,0,0,.55))">
 <path d="M712 376 C 712 450, 690 520, 660 566" {ARW}/><path d="M660 566 l 20 -10 M660 566 l 1 -22" {ARW}/>
 <path d="M150 506 C 168 540, 196 560, 228 572" {ARW}/><path d="M228 572 l -20 -10 M228 572 l -21 7" {ARW}/>
 <path d="M440 690 l -18 -10 M444 708 l -22 2 M452 724 l -14 14" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>
 <g transform="translate(64,1008)">
  <path d="M4 40 h104 v26 a40 40 0 0 1 -40 40 h-24 a40 40 0 0 1 -40 -40 z" {LINE}/>
  <path d="M108 48 h12 a14 14 0 0 1 0 28 h-14" {LINE}/><path d="M-6 114 h124" {LINE}/>
  <path d="M38 6 c-8 8 8 14 0 24 M58 2 c-8 8 8 14 0 26 M78 6 c-8 8 8 14 0 24" {LINE}/>
 </g>
 <path d="M300 1032 C 268 1036, 236 1046, 210 1064" {ARW}/><path d="M210 1064 l 21 -2 M210 1064 l 8 -19" {ARW}/>
</svg>'''
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="t" id="massage-feed"><div class="shade"></div>{OV}
<img class="lg" src="../assets/logo-sunari-color-dark.png" alt="">
<div class="tr">Tempat<br>senja pulang</div>
<div class="hl"><h1>Lelah seharian?</h1><h2>saatnya dimanjakan</h2><p>Traditional Massage di<br>SunaRi Beach Resort Selayar</p></div>
<div class="hw" style="left:640px;top:296px;transform:rotate(-4deg)">Tekanan sesuai<br>keinginan</div>
<div class="hw" style="left:46px;top:430px;transform:rotate(-5deg)">Pikiran<br>lebih tenang</div>
<div class="hw" style="left:312px;top:1000px;transform:rotate(-4deg)">Teh hangat<br>setelah sesi</div>
<div class="row">{"".join(f"<div>{i}<span>{t}</span></div>" for i, t in ICONS)}</div>
<div class="cta"><div class="tag">Lepas lelah, sambut senja</div>
<div class="r"><div class="price"><b>250K</b><span>per orang</span></div><div class="btn">{PHONE}{WA}</div></div></div>
</div></body></html>'''
(H / "massage_feed.html").write_text(html); print("ok feed")
