"""Foto senja 31 Des 2026 + stempel tanggal, jam, lokasi (9:16 dan 4:5). Jam dari waktu unggah (18.00 WITA), foto tanpa EXIF.
Run: python3 social/build_stempel_senja_31des.py && node social/render_stempel_senja_31des.js && python3 social/export_stempel_senja_31des.py"""
import pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
TGL, JAM, LOK1, LOK2 = "31 Desember 2026", "18.00 WITA", "SunaRi Beach Resort", "Selayar, Sulawesi Selatan"
S = [("s1", "senja/126-ketapang-matahari-tamu-siluet-kursi.jpg"), ("s2", "senja/127-ketapang-matahari-siluet-tamu-dekat.jpg")]
FMT = {"story": (1080, 1920, (9, 16), 1445, 1), "feed": (1080, 1350, (4, 5), 1050, .85)}  # blok di bidang gelap kursi, di bawah kepala tamu; feed tetap di dalam potongan grid 3:4
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#111;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;color:#FBF4EC;margin-bottom:20px}.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vb{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(0deg,rgba(30,13,3,.42),rgba(30,13,3,0))}
.rg{position:absolute;left:0;right:0;background:radial-gradient(ellipse 58% 50% at 50% 50%,rgba(30,13,3,.42),rgba(30,13,3,0))}
.sh{text-shadow:0 2px 14px rgba(30,13,3,.75),0 0 3px rgba(30,13,3,.35)}
.st{position:absolute;left:0;right:0;text-align:center;transform-origin:50% 0}
.dt{font-size:19px;letter-spacing:.3em;text-transform:uppercase;font-weight:400;padding-left:.3em}.dt b{font-weight:700}
.lk{font-family:'Playfair Display',serif;font-size:48px;font-weight:600;line-height:1;margin-top:12px;letter-spacing:.005em}
.ln{width:44px;height:2px;background:#FDB15D;margin:12px auto 9px}
.lk2{font-family:'Playfair Display',serif;font-style:italic;font-size:28px;line-height:1.1;font-weight:400}
.pin{display:inline-block;width:12px;height:12px;border:2px solid #FDB15D;border-radius:50% 50% 50% 0;transform:rotate(-45deg);margin-right:12px;vertical-align:2px}"""
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for sid, src in S:
    for f, (w, h, r, top, k) in FMT.items():
        g = "graded/stempel31__" + src.split("/")[1].replace(".jpg", f"-{f}.png")
        grade_jernih(P / src, warm=.5, ratio=r).save(P / g)
        html.append(f'''<div class="s" id="{sid}-{f}" style="width:{w}px;height:{h}px"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vb" style="height:{h-top+60}px"></div><div class="rg" style="top:{top-90}px;height:{int(320*k)}px"></div>
<div class="st sh" style="top:{top}px;transform:scale({k})"><div class="dt">{TGL} · <b>{JAM}</b></div>
<div class="lk">{LOK1}</div><div class="ln"></div><div class="lk2"><span class="pin"></span>{LOK2}</div></div></div>''')
html.append('</body></html>'); (D / "stempel_senja_31des.html").write_text("\n".join(html)); print("ok")
