"""Story sore 7 Des 2026 (15.53): pergola bambu & kursi kayu menghadap laut, diapit daun blur atas-bawah; zoom 5x (115 mm). Ide foto = teknik untuk tamu. Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_pergola_7des.py && node social/render_story_pergola_7des.js && python3 social/export_story_pergola_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 1470  # pergola, kursi & laut = subjek; blok turun ke rumput gelap; foto sangat terang -> backdrop & vignette lebih gelap
S = [
 ("s1", "pantai/09-pergola-bambu-kursi-laut-zoom-7des-1553.jpg", "15.53", .5, "Ide foto", "Daun di atas,", "daun di bawah.", "zoom 5x dari taman, ketuk fokus ke kursi", None),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:440px;background:radial-gradient(ellipse 70% 52% at 50% 50%,rgba(30,13,3,.86),rgba(30,13,3,0))}.vt{height:520px;background:linear-gradient(180deg,rgba(30,13,3,.62),rgba(30,13,3,0))}.vb{height:420px;background:linear-gradient(0deg,rgba(30,13,3,.78),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-115}px"></div>
<div class="top sh">update <b>sore ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_pergola_7des.html").write_text("\n".join(html)); print("ok")
