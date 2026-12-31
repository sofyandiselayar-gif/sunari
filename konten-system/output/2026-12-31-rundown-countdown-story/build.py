"""Story 1 slide rundown "Countdown by the Sea 2027". Ubah jam/kegiatan di ACARA, lalu dari konten-system/:
python3 <folder>/build.py && node <folder>/render.js"""
from pathlib import Path
H = Path(__file__).resolve().parent; A = H.parent / "2026-12-31-malam-tahun-baru-kamar-countdown"
# Dari pemilik (final 2026-12-31)
ACARA = [("18.15", "Senja terakhir 2026", "Boleh datang lebih awal"),
         ("20.00", "Pilih tempat", "Bebas, cari yang paling nyaman"),
         ("20.30", "Dinner BBQ", "Hangat dari panggangan"),
         ("21.00", "Api unggun dinyalakan", "Musik / karaoke, ngobrol santai"),
         ("23.55", "Hitung mundur bersama", "Berdiri menghadap laut"),
         ("00.00", "Selamat Tahun Baru 2027!", "Nyalakan kembang api di area panitia")]
src = (A / "build.py").read_text().replace("((44, 1), (26, .62))", "((20, 1), (10, .58))"); ns = {}
kode = src[src.index("R = random"):src.index("x = f'''")]
a, b = kode.index("kembang(1,"), kode.index("svg = f")
kode = kode[:a] + '''kembang(1, 110, 150, 165, "#FF8552"); kembang(2, 965, 140, 170, "#FFC04D"); kembang(3, 540, 95, 105, "#FFA04A", .9)
W = ["#FFD36E", "#FFB347", "#FF8A5C", "#FF6F4E", "#FFE3B0"]; konf = []
for _ in range(170):
    X, Y = R.uniform(0, 1080), R.uniform(0, 1920)
    if 60 < X < 1020 and (240 < Y < 345 or 345 < Y < 1650): continue  # jauh dari teks
    z = R.uniform(9, 17); g = R.uniform(0, 180); w = R.choice(W)
    konf.append(f'<rect x="{X:.0f}" y="{Y:.0f}" width="{z:.0f}" height="{z*.5:.0f}" rx="2" fill="{w}" opacity="{R.uniform(.55,.95):.2f}" transform="rotate({g:.0f} {X:.0f} {Y:.0f})"/>' if R.random() < .7 else f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{z*.3:.1f}" fill="{w}" opacity=".85"/>')
art.append("".join(konf))
''' + kode[b:]
exec("import math, random\n" + kode.replace('height="1300"', 'height="2400"'), ns)
css = ns["css"].replace("url(font/", f"url(../{A.name}/font/") + """
.c{position:absolute;left:84px;right:84px;top:822px;height:700px;border-radius:32px;background:rgba(26,10,28,.74);border:2px solid rgba(255,211,110,.45)}
.hi{position:absolute;left:100px;right:100px;top:1392px;height:114px;border-radius:24px;background:linear-gradient(90deg,#FFD36E,#FF9A5C)}
.z b{color:#2A1608!important}.z i{background:#2A1608!important;box-shadow:none!important}.z span{color:#2A1608!important}
.l{position:absolute;left:366px;top:882px;width:2px;height:510px;background:linear-gradient(180deg,#FFD36E,#FF7A66)}
.r{position:absolute;left:84px;right:84px;height:100px;text-align:left}
.r b{position:absolute;left:44px;top:0;font:400 56px/68px PO;-webkit-text-stroke:1.6px currentColor;color:#FFC65C}
.r i{position:absolute;left:273px;top:24px;width:20px;height:20px;border-radius:50%;background:#FFC65C;box-shadow:0 0 0 7px #2b121d}
.r div{position:absolute;left:330px;top:6px;font-weight:600;font-size:35px;white-space:nowrap}
.r span{display:block;font-weight:500;font-size:25px;margin-top:5px;color:#F3DCC4}
"""
rows = "".join(f'<div class="r{" z" if i == len(ACARA) - 1 else ""}" style="top:{848+i*111}px"><b>{j}</b><i></i><div{" style=\'color:#2A1608;font-weight:700\'" if i == len(ACARA) - 1 else ""}>{t}<span>{k}</span></div></div>' for i, (j, t, k) in enumerate(ACARA))
x = f'''<img class="bg" src="../{A.name}/edit/langit.jpg"><div class="v" style="background:linear-gradient(180deg,rgba(28,12,34,.86) 0%,rgba(52,18,34,.62) 24%,rgba(110,34,10,.3) 44%,rgba(70,18,24,.6) 62%,rgba(40,13,28,.9) 76%,rgba(20,9,22,.98) 100%)"></div>{ns["svg"]}
<div class="t" style="top:252px;font-weight:600;font-size:27px;letter-spacing:.34em;text-indent:.34em">SUNARI BEACH RESORT</div>
<div class="t" style="top:296px;font-weight:500;font-size:24px;letter-spacing:.4em;text-indent:.4em">SELAYAR</div>
<div class="t po h" style="top:346px;font-size:262px;line-height:1;-webkit-text-stroke:7px transparent;letter-spacing:.02em;filter:drop-shadow(0 0 26px rgba(255,190,90,.55))">2027</div>
<div class="t" style="top:612px;font-weight:700;font-size:30px;letter-spacing:.24em;text-indent:.24em;color:#FFD36E">RANGKAIAN ACARA</div>
<div class="t po" style="top:656px;font-size:66px;word-spacing:.12em">NEW YEAR’S EVE DI SUNARI</div>
<div class="t" style="top:752px;font-weight:600;font-size:28px;letter-spacing:.16em;text-indent:.16em">31.12.2026 · WITA</div>
<div class="c"></div><div class="hi"></div><div class="l"></div>{rows}
<div class="b" style="top:1544px;left:190px;width:700px;height:66px;font-size:31px;gap:14px">Wajib reservasi <span style="font-weight:600">WA 0821-8903-3044</span></div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{css}</style><body><div class="s" id="s01">{x}</div></body></html>')
