"""Story 1 slide rundown "Countdown by the Sea 2027". Ubah jam/kegiatan di ACARA, lalu dari konten-system/:
python3 <folder>/build.py && node <folder>/render.js"""
from pathlib import Path
H = Path(__file__).resolve().parent; A = H.parent / "2026-12-31-malam-tahun-baru-kamar-countdown"
# USULAN: hanya jam mulai 20.00 dan api unggun 21.00 yang berasal dari pemilik
ACARA = [("20.00", "Berkumpul di tepi laut", "Selamat datang, cari tempat ternyamanmu"),
         ("20.30", "Makan malam bersama", "Di Bajoy Beach Resto"),
         ("21.00", "Api unggun dinyalakan", "Merapat, malam mulai hangat"),
         ("22.00", "Santai dan bercerita", "Mengenang 2026 ditemani suara ombak"),
         ("23.30", "Harapan untuk 2027", "Satu harapan dari setiap orang"),
         ("23.55", "Hitung mundur bersama", "Berdiri menghadap laut"),
         ("00.00", "Selamat datang, 2027", "")]
src = (A / "build.py").read_text(); ns = {}
kode = src[src.index("R = random"):src.index("x = f'''")]
a, b = kode.index("kembang(1,"), kode.index("svg = f")
kode = kode[:a] + '''kembang(1, 105, 140, 125, "#F7A7A1", .75); kembang(2, 960, 130, 130, "#FFD98A", .8)
kembang(3, 190, 415, 118, "#FFD36E"); kembang(4, 890, 412, 118, "#FFB183"); kembang(5, 540, 445, 84, "#FFE3A8")
''' + kode[b:]
exec("import math, random\n" + kode, ns)
css = ns["css"].replace("url(font/", f"url(../{A.name}/font/") + """
.c{position:absolute;left:84px;right:84px;top:822px;height:700px;border-radius:32px;background:rgba(26,10,22,.62);border:2px solid rgba(255,211,110,.45)}
.l{position:absolute;left:366px;top:882px;width:2px;height:576px;background:linear-gradient(180deg,#FFD36E,#FF7A66)}
.r{position:absolute;left:84px;right:84px;height:100px;text-align:left}
.r b{position:absolute;left:44px;top:0;font:400 56px/68px PO;-webkit-text-stroke:1.6px currentColor;color:#FFC65C}
.r i{position:absolute;left:273px;top:24px;width:20px;height:20px;border-radius:50%;background:#FFC65C;box-shadow:0 0 0 7px #2b121d}
.r div{position:absolute;left:330px;top:6px;font-weight:600;font-size:35px;white-space:nowrap}
.r span{display:block;font-weight:500;font-size:25px;margin-top:5px;color:#F3DCC4}
"""
rows = "".join(f'<div class="r" style="top:{848+i*96}px"><b>{j}</b><i></i><div{"" if k else " style=\'top:12px;color:#FFC65C\'"}>{t}<span>{k}</span></div></div>' for i, (j, t, k) in enumerate(ACARA))
x = f'''<img class="bg" src="../{A.name}/edit/langit.jpg"><div class="v" style="background:linear-gradient(180deg,rgba(52,28,30,.55) 0%,rgba(90,40,14,.16) 30%,rgba(110,34,10,.22) 45%,rgba(70,18,24,.6) 62%,rgba(40,13,28,.9) 76%,rgba(20,9,22,.98) 100%)"></div>{ns["svg"]}
<div class="t" style="top:252px;font-weight:600;font-size:27px;letter-spacing:.34em;text-indent:.34em">SUNARI BEACH RESORT</div>
<div class="t" style="top:296px;font-weight:500;font-size:24px;letter-spacing:.4em;text-indent:.4em">SELAYAR</div>
<div class="t po h" style="top:548px;font-size:136px;letter-spacing:.06em">RUNDOWN</div>
<div class="t po" style="top:694px;font-size:54px;word-spacing:.12em">COUNTDOWN BY THE SEA <span style="color:#FFC65C">2027</span></div>
<div class="t" style="top:764px;font-weight:600;font-size:28px;letter-spacing:.2em;text-indent:.2em">31.12.2026 · WITA</div>
<div class="c"></div><div class="l"></div>{rows}
<div class="t" style="top:1550px;font-weight:500;font-size:31px">Info & reservasi: 0821-8903-3044</div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{css}</style><body><div class="s" id="s01">{x}</div></body></html>')
