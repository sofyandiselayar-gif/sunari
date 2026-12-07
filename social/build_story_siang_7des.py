"""Story siang 7 Des 2026: s1 resto tirai jingga (14.17), s2 kursi berdua di bawah ketapang (14.20). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_siang_7des.py && node social/render_story_siang_7des.js && python3 social/export_story_siang_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 1620  # 790 jatuh di langit terang (sulit dibaca); 1620 di lantai/bayangan gelap, tidak menutup kursi & wastafel
S = [
 ("s1", "resto/10-resto-tirai-jingga-laut-wastafel-7des-1417.jpg", "14.17", .5, "Ide foto", "Tirai terbuka,", "laut biru.", "foto lebar dari depan bar, siang hari", None),
 ("s2", "pantai/08-kursi-berdua-ketapang-kayak-7des-1420.jpg", "14.20", .5, "Ide pose", "Duduk berdua,", "hadap laut.", "foto dari belakang, ketapang jadi atap", None),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{top-95}px"></div>
<div class="top sh">update <b>siang ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_siang_7des.html").write_text("\n".join(html)); print("ok")
