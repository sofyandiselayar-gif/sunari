"""Story "Hitung Mundur di SunaRi": malam tahun baru, 5 tipe kamar = hitungan 5..1 (7 frame, 1080x1920).
Jalankan dari konten-system/:  python3 <folder>/build.py && node <folder>/render.js"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageOps
H = Path(__file__).resolve().parent; K = H.parents[1]; F = K.parent / "assets/photos"
sys.path.insert(0, str(K / "scripts"))
from edit_foto import PRESET, koreksi
from warna import ke_srgb, simpan
(H / "edit").mkdir(exist_ok=True)

def foto(src, nama, w, h, pos=(.5, .5), preset="interior", k=.6):
    im = Image.open(F / src); im = ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile"))
    im = ImageOps.fit(im, (w * 2, h * 2), Image.LANCZOS, centering=pos)
    simpan(koreksi(im, PRESET[preset], k), H / "edit" / nama)
    return "edit/" + nama

def kembang(cx, cy, r0, r1, n, seed, op=1):
    """Kembang api garis (hiasan grafis di latar polos, bukan di dalam foto)."""
    R = random.Random(seed); o = []
    for i in range(n):
        a = 2 * math.pi * i / n; L = r1 * (1 if i % 2 == 0 else .74) * R.uniform(.94, 1.04)
        c, s = math.cos(a), math.sin(a); w = "#FDB15D" if i % 2 == 0 else "#FF8A5C"
        o.append(f'<path d="M{cx+c*r0:.0f} {cy+s*r0:.0f}L{cx+c*L:.0f} {cy+s*L:.0f}" stroke="{w}" stroke-width="3" stroke-linecap="round"/>'
                 f'<circle cx="{cx+c*(L+20):.0f}" cy="{cy+s*(L+20):.0f}" r="{5 if i%2==0 else 3.5}" fill="{w}"/>')
    return f'<g opacity="{op}">{"".join(o)}</g>'
def svg(x): return f'<svg class="art" viewBox="0 0 1080 1920" fill="none">{x}</svg>'

fnt = "../../brand/fonts/"
CSS = f"""@font-face{{font-family:PF;src:url({fnt}playfair-display-latin-400-normal.woff2)}}
@font-face{{font-family:PF;font-style:italic;src:url({fnt}playfair-display-latin-400-italic.woff2)}}
""" + "".join(f"@font-face{{font-family:MS;font-weight:{w};src:url({fnt}montserrat-latin-{w}-normal.woff2)}}\n" for w in (500, 600, 700)) + """
*{margin:0;padding:0;box-sizing:border-box}body{background:#222}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:MS;font-weight:500;color:#FBF4EC;text-align:center;
 background:linear-gradient(180deg,#0d1428 0%,#17213d 55%,#2b2a40 100%)}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.v{position:absolute;inset:0}
.art{position:absolute;inset:0;width:1080px;height:1920px}
.t{position:absolute;left:72px;right:72px}.sh{text-shadow:0 2px 18px rgba(4,6,14,.75)}
.k{font-weight:600;font-size:28px;letter-spacing:.2em;text-transform:uppercase;color:#FDB15D}
h1{font-family:PF;font-weight:400;line-height:1.08}h2{font-feature-settings:"lnum";font-family:PF;font-style:italic;font-weight:400;color:#FDB15D;line-height:1.15}
.n{position:absolute;left:0;right:0;top:240px;height:400px;font:400 330px/400px PF;font-feature-settings:"lnum"}
.f{position:absolute;left:72px;top:690px;width:936px;height:702px;display:flex;gap:12px;background:#131b33}.f img{flex:1;min-width:0;height:100%;object-fit:cover}
.logo{position:absolute;left:50%;transform:translateX(-50%);width:270px}
"""
S = []
c = foto("malam/05-a-frame-malam.jpg", "a-frame-malam.jpg", 1080, 1920, preset="natural")
S.append(f'''<img class="bg" src="{c}"><div class="v" style="background:linear-gradient(180deg,rgba(8,11,22,.82) 0%,rgba(8,11,22,.7) 30%,rgba(8,11,22,0) 50%,rgba(8,11,22,0) 72%,rgba(8,11,22,.6) 100%)"></div>
<div class="t sh" style="top:270px"><div class="k">31 Desember 2026</div><h1 style="font-size:112px;margin-top:24px">Hitung mundur</h1><h2 style="font-size:74px;margin-top:8px">mau dari kamar mana?</h2></div>
<div class="t sh" style="bottom:360px;font-weight:600;font-size:34px">Ada lima, ketuk pelan-pelan</div>''')
R = [(5, "Standard Bungalow", "Teras luas, obrolan panjang", "Queen bed, untuk berdua", [("standard-bungalow/02-kamar-sudut.jpg", (.5, .85))]),
     (4, "VIP Standard Bungalow", "Turun tangga, langsung pasir", "King bed, untuk berdua", [("vip-standard-bungalow/06-kamar-depan.jpg", (.5, .5))]),
     (3, "Superior Bungalow", "Rumah kayu di antara kelapa", "King bed, untuk berdua", [("superior-bungalow/05-kamar-tempat-tidur.jpg", (.5, .5))]),
     (2, "Family Superior Bungalow", "Satu rumah, semua bersama", "Dua lantai, untuk berenam", [("family-superior-bungalow/09-lantai-atas-4-kasur.jpg", (.5, .5))]),
     (1, "VIP Superior Bungalow", "Berendam di bawah atap kaca", "King bed dan bathtub", [("vip-superior-bungalow/04-kamar-tempat-tidur.jpg", (.85, .5)), ("vip-superior-bungalow/06-bathtub-semi-outdoor.jpg", (.5, .5))])]
for n, nama, baris, meta, fs in R:
    w = 936 if len(fs) == 1 else 462
    im = "".join(f'<img src="{foto(p, f"{n}-{i}.jpg", w, 702, pos)}">' for i, (p, pos) in enumerate(fs))
    S.append(f'''{svg(kembang(540, 446, 185, 320 + (5-n)*20, 16 + (5-n)*4, n))}<div class="n">{n}</div><div class="f">{im}</div>
<div class="t" style="top:1424px"><h1 style="font-size:62px">{nama}</h1><h2 style="font-size:44px;margin-top:8px">{baris}</h2><div style="font-size:30px;margin-top:14px">{meta}</div></div>''')
z = foto("malam/20-gazebo-berlampu-kelapa.jpg", "gazebo-malam.jpg", 1080, 1920, (.34, .5), "natural")
S.append(f'''<img class="bg" src="{z}"><div class="v" style="background:linear-gradient(180deg,rgba(8,11,22,.6) 0%,rgba(8,11,22,.5) 36%,rgba(8,11,22,.05) 52%,rgba(8,11,22,.8) 72%,rgba(8,11,22,.9) 100%)"></div>
<div class="t sh" style="top:270px"><div class="k">Selamat tahun baru</div><h1 style="font-size:250px;line-height:1;margin-top:10px;font-feature-settings:'lnum'">2027</h1><h2 style="font-size:58px;margin-top:14px">Senja pertamanya pukul 18.15 WITA</h2></div>
<div class="t sh" style="bottom:350px"><div style="font-size:34px;line-height:1.4">Ingin menginap di awal tahun?<br>Biar kami bantu lewat WhatsApp</div><h1 style="font-size:68px;margin-top:14px;font-feature-settings:'lnum'">0821-8903-3044</h1><div style="font-weight:600;font-size:28px;margin-top:14px;color:#FDB15D">#sunarisunsetmoment</div></div>
<img class="logo" src="../../../assets/logo-sunari-color-dark.png" style="top:1205px">''')
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{CSS}</style><body>' + "".join(f'<div class="s" id="s{i:02d}">{x}</div>' for i, x in enumerate(S, 1)) + "</body></html>")
