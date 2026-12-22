"""Stiker dinding bulat 20 cm + bleed 3 mm. Jalankan:
python3 qr-review/build_stiker.py && node qr-review/render.js stiker"""
from payung_lib import *

OFF, T, B = 400, 1230, 1267            # T = radius potong (100 mm), B = radius + bleed 3 mm
scene("foto-stiker.jpg", 2000, off=OFF, cy=880, r=790, g0=1335, g1=1435)

arc = lambda r, sweep: f"M{1000-r} 1000A{r} {r} 0 0 {sweep} {1000+r} 1000"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{1000-B} {1000-B} {2*B} {2*B}" width="206mm" height="206mm">
<defs><clipPath id="c"><circle cx="1000" cy="1000" r="1000"/></clipPath>
<path id="t" d="{arc(1072, 1)}"/><path id="b" d="{arc(1166, 0)}"/></defs>
<rect x="{1000-B}" y="{1000-B}" width="{2*B}" height="{2*B}" fill="#180F0B"/>
<g clip-path="url(#c)"><image href="foto-stiker.jpg" width="2000" height="2000"/>
{qr_art(1000, 270, 610)}{lights(OFF)}</g>
<image href="../assets/logo-sunari-color-dark.png" x="670" y="1838" width="660" height="222"/>
<text font-family="Playfair Display" font-style="italic" font-size="142" fill="{CREAM}" text-anchor="middle"><textPath href="#t" startOffset="50%">Titip bintang untuk senja ini</textPath></text>
<text font-family="Montserrat" font-weight="600" font-size="88" letter-spacing="5" fill="{CREAM}" text-anchor="middle"><textPath href="#b" startOffset="50%">Review tempat kami di Google</textPath></text>
</svg>'''
(DIR / "stiker.html").write_text(f'''<!doctype html><meta charset="utf-8">
{FONTS}
<style>@page{{size:206mm 206mm;margin:0}}*{{margin:0;padding:0}}body{{width:206mm;height:206mm;overflow:hidden;background:#180F0B;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
{svg}''', encoding="utf-8")
(DIR / "stiker-garis-potong.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="206mm" height="206mm" viewBox="0 0 206 206">'
    '<circle id="CutContour" cx="103" cy="103" r="100" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg>')
