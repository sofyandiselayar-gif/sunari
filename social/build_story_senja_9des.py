"""Story senja 9 Des 2026 (18.02-18.29), 5 foto, dibuat 11 Des. Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_senja_9des.py && node social/render_story_senja_9des.js && python3 social/export_story_senja_9des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = {"s5"}  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "senja/121-matahari-pelepah-tamu-jalan-9des-1802.jpg", "18.02", .5, "Ide foto", "Pelepah jadi", "bingkai blur.", "zoom 5x, pelepah dekat lensa lalu ketuk matahari", 300),
 ("s2", "senja/122-bingkai-dahan-tamu-meja-matahari-9des-1804.jpg", "18.04", .62, "Ide foto", "Senja dari", "balik dahan.", "zoom 3x dari bawah pohon, biarkan tamu jadi siluet", 300),
 ("s3", "senja/123-awan-jingga-kayak-kecil-pulau-9des-1814.jpg", "18.14", .5, "Ide foto", "Awan menyala,", "kayak mungil.", "zoom 5x, taruh kayak di sepertiga bawah", 1550),
 ("s4", "senja/124-kayak-pendayung-bawah-daun-9des-1814.jpg", "18.14", .5, "Ide foto", "Kayak di", "bawah daun.", "zoom 5x, sisakan daun gelap di atas frame", 1500),
 ("s5", "senja/125-kelapa-siluet-pergola-lampu-9des-1829.jpg", "18.29", .5, "Ide foto", "Tunggu lampu", "menyala.", "lensa 1x, ketuk langit terang agar rumput tetap gelap", 1350),
]
html = ['<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>' + CSS + '.rg{height:400px;background:radial-gradient(ellipse 66% 46% at 50% 50%,rgba(30,13,3,.5),rgba(30,13,3,0))}.vt{height:240px;background:linear-gradient(180deg,rgba(30,13,3,.32),rgba(30,13,3,0))}.vb{height:300px;background:linear-gradient(0deg,rgba(30,13,3,.5),rgba(30,13,3,0))}\n.rg.soft{height:380px;background:radial-gradient(ellipse 60% 45% at 50% 50%,rgba(30,13,3,.45),rgba(30,13,3,0))}</style></head><body>']
for sid, src, t, cx, k, b, i, sm, top in S:
    top = top or TOP; g = "graded/" + src.replace("/", "__").replace(".jpg", ".png")
    grade_jernih(P / src, cx=cx, warm=.4).save(P / g)
    html.append(f'''<div class="s" id="{sid}"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg{' soft' if sid in SOFT else ''}" style="top:{top-115}px"></div>
<div class="top sh">senja <b>9 Desember.</b></div>
<div class="ref sh" style="top:{top}px"><div class="rk">{k}</div><div class="rh"><b>{b}</b> <i>{i}</i></div><div class="rs">{sm}</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>9 Des · {t} WITA</div></div>''')
html.append('</body></html>'); (D / "story_senja_9des.html").write_text("\n".join(html)); print("ok")
