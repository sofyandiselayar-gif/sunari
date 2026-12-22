"""Kartu 'Matahari QR'. Jalankan: python3 qr-review/build_senja.py && node qr-review/render.js senja"""
import pathlib, random, math, qrcode
from build import URL, DIR

W, H = 1050, 1480                      # satuan = 0,1 mm (A6)
CX, CY, R = 525, 700, 440              # matahari
INK, CORAL, CREAM = "#5A3E31", "#FF8A5C", "#FBF4EC"

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0)
qr.add_data(URL); qr.make(fit=True)
m = qr.get_matrix(); n = len(m)
s = 13.6; x0, y0 = CX - n*s/2, CY - n*s/2

def finder(i, j):
    return (i < 7 and j < 7) or (i < 7 and j >= n-7) or (i >= n-7 and j < 7)

art = []
# butiran cahaya di tepi matahari (hiasan, di luar zona tenang 4 modul)
random.seed(7)
for j in range(-12, n+12):
    for i in range(-12, n+12):
        if -4 <= i < n+4 and -4 <= j < n+4: continue
        x, y = x0+(i+.5)*s, y0+(j+.5)*s
        d = math.hypot(x-CX, y-CY)
        if d < R-12 and random.random() < .55:
            art.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*.3:.1f}" fill="{CORAL}" opacity="{.9 - .5*d/R:.2f}"/>')
# modul QR bulat
for j in range(n):
    for i in range(n):
        if m[j][i] and not finder(j, i):
            art.append(f'<circle cx="{x0+(i+.5)*s:.1f}" cy="{y0+(j+.5)*s:.1f}" r="{s*.48:.1f}" fill="{INK}"/>')
for i, j in ((0, 0), (n-7, 0), (0, n-7)):
    x, y = x0+i*s, y0+j*s
    art.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{7*s}" height="{7*s}" rx="{2*s}" fill="{INK}"/>'
               f'<rect x="{x+s:.1f}" y="{y+s:.1f}" width="{5*s}" height="{5*s}" rx="{1.2*s}" fill="{CREAM}"/>'
               f'<rect x="{x+2*s:.1f}" y="{y+2*s:.1f}" width="{3*s}" height="{3*s}" rx="{.9*s}" fill="{INK}"/>')

HZ = 1090                              # garis cakrawala
# pantulan matahari di laut
refl = "".join(f'<rect x="{CX-w/2}" y="{HZ+18+k*24}" width="{w}" height="7" rx="3.5" fill="{c}" opacity="{.85-k*.14}"/>'
               for k, (w, c) in enumerate([(560, "#FFD08A"), (420, "#FFB071"), (300, CORAL), (180, CORAL), (90, CORAL)]))

def star(x, y, r):
    p = " ".join(f"{x+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5):.1f}" for k in range(10))
    return f'<polygon points="{p}" fill="#FFD08A"/>'
stars = "".join(star(CX+(k-2)*68, 1345 - (2-abs(k-2))*12, 24) for k in range(5))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="none">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{CREAM}"/><stop offset=".25" stop-color="#FDE3C3"/><stop offset=".6" stop-color="#FFBE85"/><stop offset=".85" stop-color="#F58C78"/><stop offset="1" stop-color="#B9687A"/></linearGradient></defs>
<rect width="{W}" height="{HZ}" fill="url(#sky)"/>
<circle cx="{CX}" cy="{CY}" r="{R+38}" fill="{CREAM}" opacity=".28"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="{CREAM}"/>
{"".join(art)}
<rect y="{HZ}" width="{W}" height="{H-HZ}" fill="{INK}"/>
{refl}
<g fill="{CREAM}" text-anchor="middle">
<text x="{CX}" y="1275" font-family="Playfair Display" font-style="italic" font-size="62">Titip bintang untuk senja ini</text>
<text x="{CX}" y="1400" font-family="Montserrat" font-weight="600" font-size="27">Pindai mataharinya · Ulas kami di Google</text>
<text x="{CX}" y="1443" font-family="Montserrat" font-size="24" opacity=".85">Scan the sun · Leave us a review</text>
</g>
{stars}
<image href="../assets/logo-sunari-color.png" x="300" y="35" width="450" height="200"/>
</svg>'''

(DIR / "senja.html").write_text(f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Montserrat:wght@400;600&display=swap" rel="stylesheet">
<style>@page{{size:105mm 148mm;margin:0}}*{{margin:0;padding:0}}body{{width:105mm;height:148mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
{svg}''', encoding="utf-8")
