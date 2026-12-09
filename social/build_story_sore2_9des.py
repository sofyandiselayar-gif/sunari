"""Story sore 9 Des 2026 (16.27), 2 foto perahu & kursi. Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_sore2_9des.py && node social/render_story_sore2_9des.js && python3 social/export_story_sore2_9des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = {"s5"}  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "pantai/18-ketapang-kursi-perahu-laut-zoom-9des-1627.jpg", "16.27", .5, "Ide foto", "Bingkai daun", "dan kursi.", "zoom 3x, ketapang di atas, kursi di bawah", 880),
 ("s2", "pantai/19-perahu-nelayan-kursi-zoom-9des-1627.jpg", "16.27", .5, "Ide foto", "Perahu lewat,", "tetap tajam.", "zoom 5x, ketuk perahu, ikuti geraknya", 1200),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:400px;background:radial-gradient(ellipse 66% 46% at 50% 50%,rgba(30,13,3,.5),rgba(30,13,3,0))}.vt{height:240px;background:linear-gradient(180deg,rgba(30,13,3,.32),rgba(30,13,3,0))}.vb{height:300px;background:linear-gradient(0deg,rgba(30,13,3,.5),rgba(30,13,3,0))}\n.rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if sid in SOFT else ''}" style="top:{top-115}px"></div>
<div class="top sh">update <b>sore ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_sore2_9des.html").write_text("\n".join(html)); print("ok")
