"""Seri story 6 Des 2026 sore-malam (17.49 - 19.37 WITA). Grading jernih (standar mulai 6 Des).
Run: python3 social/build_story_6des.py && node social/render_story_6des.js && python3 social/export_story_6des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790
# (id, foto, jam, label, cx, kicker, tebal, miring, kecil, top blok atau None=790)
# top lain dari 790 hanya bila 790 menutup wajah, kapal, matahari atau lampu
S = [
 ("s1", "resto/07-coco-bar-dayung-cahaya-sore-6des-1749.jpg", "17.49", "senja", .5, "Ide foto", "Sudut bar,", "laut di kiri.", "foto dari meja bar, cahaya kiri", None),
 ("s2", "resto/08-coco-bar-barista-minuman-6des-1750.jpg", "17.50", "senja", .5, "Ide foto", "Gelas depan,", "bar di latar.", "lensa 0.6x, barista jadi latar", 1470),
 ("s3", "senja/110-kayak-sendiri-kapal-cakrawala-6des-1754.jpg", "17.54", "senja", .5, "Ide pose", "Dayung sendiri,", "kapal jauh.", "zoom 3x dari bawah ketapang", 480),
 ("s4", "senja/111-kayak-ketapang-drone-6des-1754.jpg", "17.54", "senja", .5, "Ide foto", "Mundur,", "ketapang jadi atap.", "kayak kecil, langit luas", 1400),
 ("s5", "senja/112-kayak-siluet-langit-emas-6des-1802.jpg", "18.02", "senja", .5, "Ide pose", "Berhenti,", "nikmati senja.", "siluet penuh, cakrawala lurus", 430),
 ("s6", "malam/25-taman-lampu-meja-tamu-6des-1925.jpg", "19.25", "malam", .5, "Ide foto", "Di rumput,", "lampu menyala.", "foto dari jauh, hp stabil", 1400),
 ("s7", "resto/09-pendopo-meja-bundar-atap-simetris-6des-1937.jpg", "19.37", "malam", .5, "Ide foto", "Meja di depan,", "atap simetris.", "hp rendah di tepi meja, tengah lurus", 1420),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for sid, src, jam, lab, cx, k, b, i, sm, top in S:
    g = "graded/" + src.replace("/", "__").replace(".jpg", ".png"); grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    top = top or TOP
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-95}px"></div>
<div class="top sh">update <b>{lab} ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{jam} WITA</div></div>''')
    print("graded", sid)
html.append('</body></html>'); (D / "story_6des.html").write_text("\n".join(html))
