"""Story 1 slide "Countdown by the Sea 2027" + kamar, mengikuti contoh desain dari pemilik.
Dari konten-system/: python3 <folder>/build.py && node <folder>/render.js"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageOps
H = Path(__file__).resolve().parent; K = H.parents[1]; F = K.parent / "assets/photos"
sys.path.insert(0, str(K / "scripts"))
from edit_foto import PRESET, koreksi
from warna import ke_srgb, simpan

def foto(src, nama, w, h, pos, preset, k):
    im = Image.open(F / src); im = ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile"))
    simpan(koreksi(ImageOps.fit(im, (w * 2, h * 2), Image.LANCZOS, centering=pos), PRESET[preset], k), H / "edit" / nama)
foto("senja/66-matahari-setengah-kayak-1754.jpg", "langit.jpg", 1080, 1920, (.5, .5), "sunset", .6)
foto("vip-standard-bungalow/05-kamar-sudut.jpg", "kamar.jpg", 880, 500, (.5, .55), "interior", .6)

R = random.Random(27); defs = []; art = []
def kembang(i, cx, cy, r, w, op=1):
    defs.append(f'<radialGradient id="g{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset=".12" stop-color="{w}" stop-opacity="0"/><stop offset=".55" stop-color="{w}" stop-opacity=".75"/><stop offset="1" stop-color="{w}"/></radialGradient>')
    defs.append(f'<radialGradient id="h{i}"><stop offset="0" stop-color="{w}" stop-opacity=".07"/><stop offset="1" stop-color="{w}" stop-opacity="0"/></radialGradient>')
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r*1.5:.0f}" fill="url(#h{i})"/>']
    for lap, (n, f) in enumerate(((44, 1), (26, .62))):
        for k in range(n):
            a = 2 * math.pi * (k + R.uniform(-.4, .4)) / n; L = r * f * R.uniform(.76, 1.04)
            c, s = math.cos(a), math.sin(a); x, y = cx + c * L, cy + s * L + r * .09
            o.append(f'<path d="M{cx+c*r*.1:.1f} {cy+s*r*.1:.1f}Q{cx+c*L*.6:.1f} {cy+s*L*.6:.1f} {x:.1f} {y:.1f}" stroke="url(#g{i})" stroke-width="2.6" stroke-linecap="round"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{3.6-lap:.1f}" fill="#FFF0D0"/>')
    for _ in range(18):
        a = R.uniform(0, 6.283); L = r * R.uniform(.3, 1.22)
        o.append(f'<circle cx="{cx+math.cos(a)*L:.1f}" cy="{cy+math.sin(a)*L:.1f}" r="1.6" fill="{w}"/>')
    art.append(f'<g opacity="{op}" filter="url(#gl)">{"".join(o)}</g>')
kembang(1, 105, 140, 125, "#F7A7A1", .75); kembang(2, 960, 130, 130, "#FFD98A", .8)
kembang(3, 232, 485, 178, "#FFD36E"); kembang(4, 848, 468, 180, "#FFB183"); kembang(5, 545, 545, 126, "#FFE3A8")
svg = f'<svg class="a" viewBox="0 0 1080 1920" fill="none"><defs>{"".join(defs)}<filter id="b" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="30"/></filter><filter id="gl" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1500" height="1300"><feGaussianBlur stdDeviation="6" result="x"/><feMerge><feMergeNode in="x"/><feMergeNode in="x"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>{"".join(art)}</svg>'
WA = '<svg width="42" height="42" viewBox="0 0 32 32"><path fill="#2A1608" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3z"/><path fill="#F5B23F" d="M12.1 9.3c-.3-.6-.5-.6-.9-.6-.9 0-2.2.9-2.2 2.8 0 3.900 5.200 9.700 9.800 9.700 2.200 0 3.500-1.200 3.500-2.800 0-.4 0-.6-.4-.8l-2.700-1.300c-.4-.2-.7-.1-.9.2l-1 1.300c-.2.2-.5.300-.8.1-1.800-.8-3.300-2.200-4.200-3.900-.2-.3-.1-.6.1-.8l.8-1c.2-.2.2-.5.1-.8z"/></svg>'
f = "../../brand/fonts/montserrat-latin-"
css = "".join(f"@font-face{{font-family:MS;font-weight:{w};src:url({f}{w}-normal.woff2)}}" for w in (400, 500, 600, 700)) + """
@font-face{font-family:PO;src:url(font/poiret-one-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;background:#1a0d18;color:#FFF3E2;font-family:MS;text-align:center}
.bg,.v,.a{position:absolute;inset:0;width:1080px;height:1920px}
.t{position:absolute;left:0;right:0;white-space:nowrap;text-shadow:0 2px 12px rgba(30,10,8,.6)}
.po{font-family:PO;-webkit-text-stroke:1.6px currentColor}
.h{font-size:152px;line-height:1.1;letter-spacing:.02em;text-shadow:none;background:linear-gradient(180deg,#FFD36E 22%,#FFA24A 52%,#FF7A66 82%);-webkit-background-clip:text;color:transparent;-webkit-text-stroke:3px transparent;filter:drop-shadow(0 2px 10px rgba(30,10,8,.55))}
.p{position:absolute;left:100px;top:914px;width:880px;height:384px;object-fit:cover;object-position:50% 62%;border-radius:28px;border:2px solid rgba(255,211,110,.75)}
.b{position:absolute;left:225px;width:630px;height:100px;border-radius:50px;background:#F5B23F;color:#2A1608;font-weight:700;font-size:33px;letter-spacing:.02em;display:flex;align-items:center;justify-content:center;gap:24px}
"""
x = f'''<img class="bg" src="edit/langit.jpg"><div class="v" style="background:linear-gradient(180deg,rgba(52,28,30,.55) 0%,rgba(90,40,14,.16) 30%,rgba(110,34,10,.22) 45%,rgba(70,18,24,.6) 60%,rgba(40,13,28,.9) 70%,rgba(26,12,26,.97) 80%,rgba(20,9,22,.98) 100%)"></div>{svg}
<div class="t" style="top:252px;font-weight:600;font-size:27px;letter-spacing:.34em;text-indent:.34em">SUNARI BEACH RESORT</div>
<div class="t" style="top:296px;font-weight:500;font-size:24px;letter-spacing:.4em;text-indent:.4em">SELAYAR</div>
<div class="t po h" style="top:672px;word-spacing:.16em">MALAM INI!</div>
<div class="t" style="top:842px;font-weight:600;font-size:32px;letter-spacing:.2em;text-indent:.2em">MULAI PUKUL 20.00 WITA</div>
<img class="p" src="edit/kamar.jpg">
<div class="t po" style="top:1322px;font-size:60px;word-spacing:.12em;letter-spacing:.03em">COUNTDOWN BY THE SEA <span style="color:#FFC65C">2027</span></div>
<div class="t" style="top:1412px;font-weight:500;font-size:31px">Rayakan di tepi laut, lelap di kamar kayu</div>
<div class="b" style="top:1486px">{WA}Reservasi via WhatsApp</div>
<div class="t" style="top:1602px;font-weight:500;font-size:29px;letter-spacing:.04em">0821-8903-3044</div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{css}</style><body><div class="s" id="s01">{x}</div></body></html>')
