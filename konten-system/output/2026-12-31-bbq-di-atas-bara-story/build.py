"""Story 1 slide BBQ di atas bara (foto asli 31 Des 2026, 19.24). Dari konten-system/: python3 <folder>/build.py && node <folder>/render.js"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
H = Path(__file__).resolve().parent; K = H.parents[1]; sys.path.insert(0, str(K / "scripts"))
from edit_foto import PRESET, koreksi
from warna import ke_srgb, simpan
im = Image.open(K / "mentah/2026-12-bbq-tahun-baru/31des-1924-ikan-ayam-cumi-bakar.jpg")
im = ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile"))
import numpy as np
from PIL import Image, ImageFilter
# Koreksi warna: bara terekam magenta oleh sensor HP, geser rona ke jingga (isi foto tidak berubah)
h = np.array(im.convert("HSV")).astype(float); hue = h[..., 0] * 360 / 255
m = np.clip((h[..., 1] - 100) / 35, 0, 1) * np.clip((h[..., 2] - 22) / 22, 0, 1) * np.clip((hue - 262) / 12, 0, 1) * np.clip((352 - hue) / 8, 0, 1)
m = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2))
o = h.copy(); o[..., 0] = 20 * 255 / 360; o[..., 2] = np.clip(h[..., 2] * 1.05, 0, 255)
im = Image.composite(Image.fromarray(o.astype("uint8"), "HSV").convert("RGB"), im, m)
(H / "edit" / "bara").mkdir(exist_ok=True); im.save(H / "edit" / "bara" / "31des-1924-ikan-ayam-cumi-bakar.jpg", quality=96, subsampling=0)
im = im.point(lambda v: round(255 * (v / 255) ** .86))  # sedikit lebih terang
simpan(koreksi(ImageOps.fit(im, (2160, 3840), Image.LANCZOS), PRESET["sunset"], .5), H / "edit/foto.jpg")
# Kembang api & konfeti: ilustrasi grafis, fungsi sama dengan story countdown
A = H.parent / "2026-12-31-malam-tahun-baru-kamar-countdown"; q = (A / "build.py").read_text().replace("((44, 1), (26, .62))", "((20, 1), (10, .58))")  # garis renggang
ns = {}
q = q[q.index("R = random"):q.index("WA = ")]; a, b = q.index("kembang(1,"), q.index("svg = f")
exec("import math, random\n" + q[:a] + '''kembang(1, 120, 104, 118, "#FF8552"); kembang(2, 940, 210, 165, "#FFC04D"); kembang(3, 500, 105, 80, "#FFA04A", .9)
for _ in range(120):
    X, Y = R.uniform(0, 1080), R.choice((R.uniform(0, 235), R.uniform(1665, 1920)))
    w = R.choice(["#FFD36E", "#FFB347", "#FF8A5C", "#FF6F4E", "#FFE3B0"]); z = R.uniform(9, 16)
    if R.random() < .55: art.append(f'<rect x="{X:.0f}" y="{Y:.0f}" width="{z:.0f}" height="{z*.5:.0f}" rx="2" fill="{w}" opacity=".85" transform="rotate({R.uniform(0,180):.0f} {X:.0f} {Y:.0f})"/>')
''' + q[b:], ns)
f = "../../brand/fonts/montserrat-latin-"
css = "".join(f"@font-face{{font-family:MS;font-weight:{w};src:url({f}{w}-normal.woff2)}}" for w in (500, 600, 700)) + """
@font-face{font-family:PO;src:url(../2026-12-31-malam-tahun-baru-kamar-countdown/font/poiret-one-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;color:#FFF3E2;font-family:MS;font-weight:500}
.bg,.v,.a{position:absolute;inset:0;width:1080px;height:1920px}
.t{position:absolute;left:72px;white-space:nowrap;text-shadow:0 2px 14px rgba(25,10,10,.7),0 0 3px rgba(25,10,10,.4)}
.po{font-family:PO;line-height:1.08;-webkit-text-stroke:2.6px currentColor}
"""
x = f'''<img class="bg" src="edit/foto.jpg"><div class="v" style="background:linear-gradient(180deg,rgba(20,12,30,.92) 0%,rgba(24,12,28,.78) 25%,rgba(24,12,28,.4) 32%,rgba(0,0,0,0) 37%,rgba(0,0,0,0) 62%,rgba(12,6,10,.8) 74%,rgba(12,6,10,.9) 100%)"></div>{ns["svg"]}
<div class="t" style="top:254px;font-weight:700;font-size:30px;line-height:1.35;letter-spacing:.1em;color:#FFD36E">RANGKAIAN ACARA<br>NEW YEAR’S EVE DI SUNARI</div>
<div class="t po" style="top:346px;font-size:104px">Sudah di</div>
<div class="t po" style="top:454px;font-size:104px;color:#FFC65C">atas bara</div>
<div class="t" style="top:588px;font-size:32px;line-height:1.4">Ikan, ayam, dan cumi.</div>
<div class="t" style="top:1356px;font-weight:700;font-size:28px;letter-spacing:.16em;color:#FFD36E">DINNER BBQ</div>
<div class="t po" style="top:1398px;font-size:92px">20.30 WITA</div>
<div class="t" style="top:1526px;height:62px;border-radius:31px;padding:0 30px;display:flex;align-items:center;gap:16px;background:#F5B23F;color:#2A1608;text-shadow:none;font-weight:700;font-size:30px">Wajib reservasi <span style="font-weight:600">WA 0821-8903-3044</span></div>
<div class="t" style="left:auto;right:72px;top:1356px;font-weight:700;font-size:28px;letter-spacing:.16em;color:#FFD36E">MENUJU</div>
<div class="t po" style="left:auto;right:66px;top:1392px;font-size:136px;line-height:1;text-shadow:none;-webkit-text-stroke:4px transparent;background:linear-gradient(180deg,#FFD36E 20%,#FFA24A 52%,#FF7A66 82%);-webkit-background-clip:text;color:transparent">2027</div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{css}</style><body><div class="s" id="s01">{x}</div></body></html>')
