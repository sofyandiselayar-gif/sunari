"""Poster dinding A4 dengan foto senja. Jalankan:
python3 qr-review/build_foto.py && node qr-review/render.js foto"""
import qrcode
from PIL import Image, ImageOps
from build import URL, DIR

im = ImageOps.exif_transpose(Image.open(DIR.parent / "assets/photos/senja/17-kayak-berdua.jpg")).convert("RGB")
im.crop((0, 560, 1800, 1865)).save(DIR / "foto-senja.jpg", quality=92)   # matahari + kayak

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0)
qr.add_data(URL); qr.make(fit=True)
m = qr.get_matrix(); n = len(m)
INK, CREAM = "#5A3E31", "#FBF4EC"
s = 19; x0, y0 = 1000 - n*s/2, 1760
art = [f'<circle cx="{x0+(i+.5)*s}" cy="{y0+(j+.5)*s}" r="{s*.48}" fill="{INK}"/>'
       for j in range(n) for i in range(n)
       if m[j][i] and not ((i < 7 and j < 7) or (i < 7 and j >= n-7) or (i >= n-7 and j < 7))]
for i, j in ((0, 0), (n-7, 0), (0, n-7)):
    x, y = x0+i*s, y0+j*s
    for k, rx, c in ((0, 2, INK), (1, 1.2, CREAM), (2, .9, INK)):
        art.append(f'<rect x="{x+k*s}" y="{y+k*s}" width="{(7-2*k)*s}" height="{(7-2*k)*s}" rx="{rx*s}" fill="{c}"/>')

(DIR / "foto.html").write_text(f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>@page{{size:210mm 297mm;margin:0}}*{{margin:0;padding:0}}body{{width:200mm;height:282.8mm;padding:7.1mm 5mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
<svg viewBox="0 0 2000 2828" width="200mm" height="282.8mm">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1A12" stop-opacity=".6"/><stop offset="1" stop-color="#2B1A12" stop-opacity="0"/></linearGradient></defs>
<rect width="2000" height="2828" fill="{CREAM}"/>
<image href="foto-senja.jpg" width="2000" height="1450"/>
<rect width="2000" height="460" fill="url(#g)"/>
<text x="1000" y="205" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="132" fill="{CREAM}">Titip bintang untuk senja ini</text>
<image href="../assets/logo-sunari-color.png" x="640" y="1465" width="720" height="270"/>
{"".join(art)}
<g fill="{INK}" text-anchor="middle" font-family="Montserrat">
<text x="1000" y="2703" font-weight="600" font-size="58">Pindai · Beri bintang · Ulas kami di Google</text>
<text x="1000" y="2778" font-weight="500" font-size="44">Scan · Rate · Review us on Google</text>
</g></svg>''', encoding="utf-8")
