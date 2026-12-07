"""Story sore 7 Des 2026 (16.12-16.18), 5 foto pantai & taman. Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_sore_7des.py && node social/render_story_sore_7des.js && python3 social/export_story_sore_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = {"s5"}  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "pantai/10-kamboja-lampu-laut-kursi-7des-1612.jpg", "16.12", .5, "Ide foto", "Bunga di sudut,", "laut di tengah.", "zoom 3x, sisakan kamboja di pojok frame", 1560),
 ("s2", "pantai/11-kelapa-ayunan-lampu-7des-1613.jpg", "16.13", .5, "Ide foto", "Dari bawah,", "kelapa menjulang.", "HP dekat tanah, lensa 1x, arahkan ke pucuk", 1600),
 ("s3", "pantai/12-sepeda-air-balik-daun-7des-1614.jpg", "16.14", .5, "Ide foto", "Dari teduh,", "warna menyala.", "zoom 5x dari balik daun, ketuk fokus ke sepeda air", 1600),
 ("s4", "taman/19-bungalow-jendela-bougenvil-7des-1615.jpg", "16.15", .5, "Ide foto", "Bunga di bawah,", "rumah di atas.", "zoom 5x, bougenvil di sepertiga bawah", 230),
 ("s5", "pantai/13-ayunan-laut-zoom-7des-1618.jpg", "16.18", .5, "Ide foto", "Satu ayunan,", "banyak ruang.", "zoom 5x, taruh ayunan di sepertiga kanan", 420),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:440px;background:radial-gradient(ellipse 70% 52% at 50% 50%,rgba(30,13,3,.86),rgba(30,13,3,0))}.vt{height:300px;background:linear-gradient(180deg,rgba(30,13,3,.5),rgba(30,13,3,0))}.vb{height:420px;background:linear-gradient(0deg,rgba(30,13,3,.78),rgba(30,13,3,0))}\n.rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if sid in SOFT else ''}" style="top:{top-115}px"></div>
<div class="top sh">update <b>sore ini.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>{t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_sore_7des.html").write_text("\n".join(html)); print("ok")
