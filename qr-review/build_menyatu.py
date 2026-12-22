"""Poster A4: QR sebagai matahari di dalam foto senja. Jalankan:
python3 qr-review/build_menyatu.py && node qr-review/render.js menyatu"""
import math, qrcode
from PIL import Image, ImageOps, ImageDraw, ImageFilter
from build import URL, DIR

# --- foto: langit diperpanjang ke atas supaya ada ruang untuk matahari QR
W, H, OFF = 1800, 2546, 530
ph = ImageOps.exif_transpose(Image.open(DIR.parent / "assets/photos/senja/17-kayak-berdua.jpg")).convert("RGB")
sky = ph.crop((0, 0, W, 60)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
fade = Image.new("L", (1, H))
for y in range(H): fade.putpixel((0, y), int(215 * max(0, 1 - y / (OFF + 250)) ** 1.1))
sky = Image.composite(Image.new("RGB", (W, H), (46, 24, 30)), sky, fade.resize((W, H)))
mask = Image.new("L", ph.size, 255); d = ImageDraw.Draw(mask)
for y in range(300): d.line([(0, y), (W, y)], fill=int(255 * y / 300))
sky.paste(ph, (0, OFF), mask)
sky.save(DIR / "foto-menyatu.jpg", quality=92)

INK, CREAM, GOLD = "#4A2A1E", "#FFF6E6", "#FFD08A"
CX, CY, R, HZ = 1000, 1060, 640, 1700

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0)
qr.add_data(URL); qr.make(fit=True)
m = qr.get_matrix(); n = len(m)
s = 780 / n; x0, y0 = CX - 390, CY - 390
art = [f'<circle cx="{x0+(i+.5)*s:.1f}" cy="{y0+(j+.5)*s:.1f}" r="{s*.48:.1f}" fill="{INK}"/>'
       for j in range(n) for i in range(n)
       if m[j][i] and not ((i < 7 and j < 7) or (i < 7 and j >= n-7) or (i >= n-7 and j < 7))]
for i, j in ((0, 0), (n-7, 0), (0, n-7)):
    x, y = x0+i*s, y0+j*s
    for k, rx, c in ((0, 2, INK), (1, 1.2, CREAM), (2, .9, INK)):
        art.append(f'<rect x="{x+k*s:.1f}" y="{y+k*s:.1f}" width="{(7-2*k)*s:.1f}" height="{(7-2*k)*s:.1f}" rx="{rx*s:.1f}" fill="{c}"/>')

# pantulan matahari di air
refl = "".join(f'<rect x="{CX-w/2}" y="{HZ+16+k*34}" width="{w}" height="{11-k}" rx="5" fill="{GOLD}" opacity="{.8-k*.15}"/>'
               for k, w in enumerate((640, 470, 330, 210, 110)))

def star(x, y, r):
    p = " ".join(f"{x+(r if k%2==0 else r*.44)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.44)*math.cos(k*math.pi/5):.1f}" for k in range(10))
    return f'<polygon points="{p}" fill="#F28A3C"/>'
stars = "".join(star(CX+(k-2)*82, 1555 + (abs(k-2)**2)*-9, 32) for k in range(5))

(DIR / "menyatu.html").write_text(f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>@page{{size:210mm 297mm;margin:0}}*{{margin:0;padding:0}}body{{width:200mm;height:282.8mm;padding:7.1mm 5mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
<svg viewBox="0 0 2000 2828" width="200mm" height="282.8mm">
<defs>
<radialGradient id="glow"><stop offset=".55" stop-color="#FFB34D" stop-opacity=".9"/><stop offset="1" stop-color="#FF7A2F" stop-opacity="0"/></radialGradient>
<radialGradient id="sun"><stop offset=".72" stop-color="{CREAM}"/><stop offset="1" stop-color="#FFD595"/></radialGradient>
<linearGradient id="low" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E0F0A" stop-opacity="0"/><stop offset="1" stop-color="#1E0F0A" stop-opacity=".85"/></linearGradient>
</defs>
<image href="foto-menyatu.jpg" width="2000" height="2828" preserveAspectRatio="none"/>
<circle cx="{CX}" cy="{CY}" r="{R*1.4}" fill="url(#glow)"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#sun)"/>
{refl}
<rect y="2420" width="2000" height="408" fill="url(#low)"/>
<image href="../assets/logo-sunari-color-dark.png" x="690" y="25" width="620" height="232"/>
<text x="{CX}" y="366" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="112" fill="{CREAM}">Titip bintang untuk senja ini</text>
<text x="{CX}" y="585" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="46" letter-spacing="8" fill="{INK}">PINDAI MATAHARI</text>
{"".join(art)}
{stars}
<g fill="{CREAM}" text-anchor="middle" font-family="Montserrat">
<text x="{CX}" y="2718" font-weight="600" font-size="56">Ulas kami di Google</text>
<text x="{CX}" y="2786" font-weight="500" font-size="42">Scan the sun · Review us on Google</text>
</g></svg>''', encoding="utf-8")
