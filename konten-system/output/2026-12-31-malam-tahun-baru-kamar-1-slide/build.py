"""Story 1 slide malam tahun baru. Dari konten-system/: python3 <folder>/build.py && node <folder>/render.js"""
import re
from pathlib import Path
H = Path(__file__).resolve().parent; A = H.parent / "2026-12-31-malam-tahun-baru-kamar-story"
src = (A / "build.py").read_text()
ns = {"math": __import__("math"), "random": __import__("random")}
exec(src[src.index("def kembang"):src.index("S = []")].replace("else .74", "else .87"), ns)  # gaya & kembang api sama dengan versi 7 frame
x = f'''<img src="../{A.name}/edit/a-frame-malam.jpg" style="position:absolute;left:0;top:200px;width:1080px;height:1920px">
<div class="v" style="background:linear-gradient(180deg,#0d1428 0%,#0d1428 28%,rgba(13,20,40,.75) 37%,rgba(13,20,40,0) 50%,rgba(8,11,22,0) 58%,rgba(8,11,22,.84) 68%,rgba(8,11,22,.94) 100%)"></div>
<div style="position:absolute;inset:0 0 auto 0;height:552px;overflow:hidden">{ns["svg"](ns["kembang"](540, 452, 292, 412, 32, 1))}</div>
<div class="t sh" style="top:290px"><div class="k">Selamat tahun baru</div><h1 style="font-size:236px;line-height:1;font-feature-settings:'lnum'">2027</h1></div>
<div class="t sh" style="top:690px"><h2 style="font-size:64px;color:#FBF4EC">Sambut dari teras kamarmu</h2></div>
<img class="logo" src="../../../assets/logo-sunari-color-dark.png" style="top:1315px">
<div class="t sh" style="top:1450px"><div style="font-size:34px">Ingin menginap? Biar kami bantu</div><h1 style="font-size:68px;margin-top:8px;font-feature-settings:'lnum'">0821-8903-3044</h1></div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{ns["CSS"]}</style><body><div class="s" id="s01">{x}</div></body></html>')
