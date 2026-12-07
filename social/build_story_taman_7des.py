"""Story siang 7 Des 2026 (taman): s1 kamboja merah muda (14.39), s2 taman pandan & setapak (14.40). Soft selling di baris kecil. Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_taman_7des.py && node social/render_story_taman_7des.js && python3 social/export_story_taman_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 1120  # bidang daun tanpa bunga; daun ramai -> backdrop lebih gelap (.rg .72)
S = [
 ("s1", "taman/16-kamboja-merah-muda-7des-1439.jpg", "14.39", .5, "Ide foto", "Bunga di depan,", "kamu blur.", "dekatkan HP ke kamboja, mekar tiap hari di sini", None),
 ("s2", "taman/17-taman-pandan-setapak-7des-1440.jpg", "14.40", .5, "Ide pose", "Jalan santai,", "foto candid.", "difoto dari balik pandan, tamannya sejuk tiap siang", None),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:420px;background:radial-gradient(ellipse 66% 50% at 50% 50%,rgba(30,13,3,.72),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-115}px"></div>
<div class="top sh">update <b>siang ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_taman_7des.html").write_text("\n".join(html)); print("ok")
