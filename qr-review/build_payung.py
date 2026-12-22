"""Poster A4 full-bleed: matahari QR terbenam di balik payung & lampu gantung. Jalankan:
python3 qr-review/build_payung.py && node qr-review/render.js payung"""
import math, numpy as np, qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from build import URL, DIR

# satuan poster: 2000 x 2828; foto selebar poster mulai di y = OFF
W, H, OFF = 2000, 2828, 700
CX, CY, R, HZ = 1000, 1120, 860, OFF + 1271
K = 1.2                                              # piksel per satuan
w, h = round(W*K), round(H*K)

ph = ImageOps.exif_transpose(Image.open(DIR.parent / "assets/photos/senja/32-payung-lampu-senja-1751.jpg")).convert("RGB")
ph = np.asarray(ph.resize((w, w), Image.LANCZOS), float)
yy, xx = np.mgrid[0:h, 0:w] / K
step = lambda a, b, v: np.clip((v-a)/(b-a), 0, 1)**2 * (3-2*np.clip((v-a)/(b-a), 0, 1))
mix = lambda a, b, t: a*(1-t[..., None]) + np.asarray(b, float)*t[..., None]

# langit diteruskan ke atas, tanah gelap diteruskan ke bawah
top = np.median(ph[:60], axis=(0, 1))
img = np.empty((h, w, 3)); img[:] = top
o = round(OFF*K); n_ = min(w, h-o)
a = step(0, 260, yy[o:o+n_] - OFF)
img[o:o+n_] = img[o:o+n_]*(1-a[..., None]) + ph[:n_]*a[..., None]
img = mix(img, (150, 44, 20), .85*(1-step(0, 900, yy)))
ground = np.array((24, 15, 11.))
img = mix(img, ground, step(OFF+1700, OFF+1800, yy))

# tepi payung yang hilang karena silau matahari asli ditutup kembali
patch = Image.new("L", (w, h))
ImageDraw.Draw(patch).polygon([(x*K, y*K) for x, y in ((624, 1610), (700, 1582), (838, 1530), (985, 1470), (1020, 1636), (900, 1624), (760, 1613))], fill=255)
patch = np.asarray(patch.filter(ImageFilter.GaussianBlur(1.2)), float)/255
shade = np.array((40, 34, 38.))*(1-step(1540, 1610, yy))[..., None] + np.array((22, 15, 14.))*step(1540, 1610, yy)[..., None]
img = mix(img, shade, patch*step(38, 70, img[..., 0]))

# siluet = kanal merah gelap; matahari hanya mengisi langit di belakangnya
sky = step(95, 165, img[..., 0])
d = np.hypot(xx-CX, yy-CY)
above = (yy < HZ)
halo = np.exp(-np.clip(d-R, 0, None)/170)*.75
img = mix(img, (255, 176, 66), halo*sky*above)
t = step(CY+50, HZ, yy)[..., None]
disc = np.array((255, 247, 230.))*(1-t) + np.array((255, 178, 74.))*t
m_ = np.clip((R-d)*K+.5, 0, 1)*sky*above
img = img*(1-m_[..., None]) + disc*m_[..., None]
# cahaya matahari di permukaan laut
sea = (~above)*step(60, 130, img[..., 0])*np.exp(-((xx-CX)/620)**2)*(1-step(HZ, HZ+420, yy)*.5)
img = mix(img, (255, 186, 84), sea*.6)
rng = np.random.default_rng(1)                       # butiran halus agar gradasi tidak belang
img += rng.normal(0, 2.2, (h, w, 1))
Image.fromarray(np.clip(img, 0, 255).astype("uint8")).save(DIR / "foto-payung.jpg", quality=93)

INK, CREAM, EMBER = "#3B1D12", "#FFF7E6", "#E4521B"
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
qr.add_data(URL); qr.make(fit=True)
m = qr.get_matrix(); n = len(m); print("modul", n)
S = 670; s = S/n; x0, y0 = CX-S/2, 440
art = [f'<circle cx="{x0+(i+.5)*s:.1f}" cy="{y0+(j+.5)*s:.1f}" r="{s*.49:.1f}"/>'
       for j in range(n) for i in range(n)
       if m[j][i] and not ((i < 7 and j < 7) or (i < 7 and j >= n-7) or (i >= n-7 and j < 7))]
for i, j in ((0, 0), (n-7, 0), (0, n-7)):
    x, y = x0+i*s, y0+j*s
    art.append(f'<rect x="{x+s/2:.1f}" y="{y+s/2:.1f}" width="{6*s:.1f}" height="{6*s:.1f}" rx="{1.8*s:.1f}" fill="none" stroke="{INK}" stroke-width="{s:.1f}"/>'
               f'<rect x="{x+2*s:.1f}" y="{y+2*s:.1f}" width="{3*s:.1f}" height="{3*s:.1f}" rx="{.9*s:.1f}"/>')

# lima bintang digantung pada kabel lampu asli, di sela-sela bohlam
def star(x, y, r):
    p = " ".join(f"{x+(r if k%2==0 else r*.46)*math.sin(k*math.pi/5):.1f},{y-(r if k%2==0 else r*.46)*math.cos(k*math.pi/5):.1f}" for k in range(10))
    return f'<polygon points="{p}" fill="{EMBER}" stroke="{EMBER}" stroke-width="8" stroke-linejoin="round"/>'
wire = lambda x: OFF + np.interp(x, [0, 429, 874, 1314, 1746, 2000], [449, 522, 560, 566, 543, 514])
stars = ""
for x in (214, 651, 1094, 1530, 1846):
    y = wire(x)
    stars += f'<path d="M{x} {y:.0f}V{y+40:.0f}" stroke="{INK}" stroke-width="5"/>' + star(x, y+76, 38)

(DIR / "payung.html").write_text(f'''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Montserrat:wght@500;600&display=swap" rel="stylesheet">
<style>@page{{size:210mm 297mm;margin:0}}*{{margin:0;padding:0}}body{{width:210mm;height:297mm;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}svg{{display:block}}</style>
<svg viewBox="0 0 {W} {H}" width="210.5mm" height="297.6mm" preserveAspectRatio="none">
<image href="foto-payung.jpg" width="{W}" height="{H}" preserveAspectRatio="none"/>
<text x="{CX}" y="188" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-size="132" fill="{CREAM}">Titip bintang untuk senja ini</text>
<g fill="{INK}">{"".join(art)}</g>
<g fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"><path d="M205 1184Q320 1208 420 1219"/><path d="M375 1440L508 1467L653 1497L841 1527" stroke-width="4"/></g>
{stars}
<image href="../assets/logo-sunari-color-dark.png" x="110" y="2475" width="760" height="285" preserveAspectRatio="xMinYMid"/>
<g fill="{CREAM}" text-anchor="end" font-family="Montserrat">
<text x="1880" y="2592" font-weight="600" font-size="58">Pindai mataharinya,</text>
<text x="1880" y="2664" font-weight="600" font-size="58">ulas kami di Google</text>
<text x="1880" y="2734" font-weight="500" font-size="40" fill="#E9C9A0">Scan the sun to review us on Google</text>
</g></svg>''', encoding="utf-8")
