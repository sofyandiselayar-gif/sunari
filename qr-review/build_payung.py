"""Poster A4 full-bleed: matahari QR terbenam di balik payung & lampu gantung. Jalankan:
python3 qr-review/build_payung.py && node qr-review/render.js payung"""
from payung_lib import *

W, H, CX = 2000, 2828, 1000
scene("foto-payung.jpg", H, off=700, cy=1120, r=860)

(DIR / "payung.html").write_text(f'''<!doctype html><meta charset="utf-8">
{FONTS}
<style>@page{{size:210mm 297mm;margin:0}}*{{margin:0;padding:0}}body{{width:210mm;height:297mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
<svg viewBox="0 0 {W} {H}" width="210.5mm" height="297.6mm" preserveAspectRatio="none">
<image href="foto-payung.jpg" width="{W}" height="{H}" preserveAspectRatio="none"/>
<text x="{CX}" y="188" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="132" fill="{CREAM}">Titip bintang untuk senja ini</text>
{qr_art(CX, 440, 670)}
{lights(700)}
<image href="../assets/logo-sunari-color-dark.png" x="110" y="2475" width="760" height="285" preserveAspectRatio="xMinYMid"/>
<g fill="{CREAM}" text-anchor="end" font-family="Montserrat">
<text x="1880" y="2580" font-weight="600" font-size="76">Review tempat kami</text>
<text x="1880" y="2668" font-weight="600" font-size="76">di Google</text>
<text x="1880" y="2738" font-weight="500" font-size="40" fill="#E9C9A0">Pindai mataharinya · Scan to review us</text>
</g></svg>''', encoding="utf-8")
