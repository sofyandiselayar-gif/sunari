"""Story pagi 9 Des 2026 (07.50), taman kelapa, lensa 0.5x (13 mm). Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_pagi_9des.py && node social/render_story_pagi_9des.js && python3 social/export_story_pagi_9des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = set()  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "taman/20-kelapa-rumput-langit-biru-wide-9des-0750.jpg", "07.50", .5, "Ide foto", "Lensa 0.5x,", "kelapa makin tinggi.", "HP rendah dekat rumput, sisakan langit di atas", 1560),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:440px;background:radial-gradient(ellipse 70% 52% at 50% 50%,rgba(30,13,3,.86),rgba(30,13,3,0))}.vt{height:300px;background:linear-gradient(180deg,rgba(30,13,3,.5),rgba(30,13,3,0))}.vb{height:420px;background:linear-gradient(0deg,rgba(30,13,3,.78),rgba(30,13,3,0))}\n.rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if sid in SOFT else ''}" style="top:{top-115}px"></div>
<div class="top sh">update <b>pagi ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_pagi_9des.html").write_text("\n".join(html)); print("ok")
