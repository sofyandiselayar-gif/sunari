"""Story sore 9 Des 2026 (16.22-16.24), 5 foto pantai & taman. Ide foto = teknik untuk tamu (lensa dari EXIF: 3x=69 mm, 1x=23 mm, 5x=115 mm). Grading jernih.
Tuple: (id, foto, jam, cx, kicker, tebal, miring, kecil, top|None).
Run: python3 social/build_story_sore_9des.py && node social/render_story_sore_9des.js && python3 social/export_story_sore_9des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = 790  # tiap foto punya top sendiri: blok ditaruh di bidang tenang (langit/bayangan) agar subjek tidak tertutup
SOFT = {"s5"}  # langit biru bersih: backdrop tipis, gelap pekat terlihat seperti noda
S = [
 ("s1", "pantai/14-bohlam-kelapa-muda-ayunan-laut-9des-1622.jpg", "16.22", .5, "Ide foto", "Bohlam kecil,", "langit lebar.", "lensa 1x, sisakan bohlam di atas frame", 1420),
 ("s2", "pantai/15-dahan-kamboja-meja-bundar-laut-wide-9des-1622.jpg", "16.22", .5, "Ide foto", "Intip lewat", "dahan kamboja.", "lensa 0.5x, dahan jadi bingkai, meja di kanan", 1480),
 ("s3", "taman/21-bingkai-daun-kamboja-kelapa-wide-9des-1623.jpg", "16.23", .5, "Ide foto", "Bingkai", "daun kamboja.", "lensa 0.5x, HP di bawah daun, bunga di pojok", 1100),
 ("s4", "pantai/16-ketapang-kayak-berjejer-wide-9des-1623.jpg", "16.23", .5, "Ide foto", "Kayak berjejer", "di pasir.", "lensa 0.5x dari bawah ketapang, kayak di sepertiga bawah", 1480),
 ("s5", "pantai/17-laut-pulau-awan-zoom-9des-1624.jpg", "16.24", .5, "Ide foto", "Pulau jauh,", "jadi dekat.", "zoom 5x, garis laut di tengah, sisakan awan", 1350),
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
html.append('</body></html>'); (D / "story_sore_9des.html").write_text("\n".join(html)); print("ok")
