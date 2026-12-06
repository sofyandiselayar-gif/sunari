"""Story pagi 7 Des 2026 (06.44 WITA) #2: pelangi dibingkai daun ketapang & kursi santai kayu. Grading jernih.
Tanpa kicker "Ide foto" (permintaan user). Blok 1230 (bukan 1040 seperti story #1): 1040 menutup kaki pelangi & pulau.
Run: python3 social/build_story_pelangi2_7des.py [TOP] && node social/render_story_pelangi2_7des.js && python3 social/export_story_pelangi2_7des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 1230
CX = float(sys.argv[2]) if len(sys.argv) > 2 else .5
g = "graded/pantai__07-pelangi-ketapang-kursi-7des-0644.png"
grade_jernih(P / "pantai/07-pelangi-ketapang-kursi-7des-0644.jpg", cx=CX, warm=.3).save(P / g)
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="s" id="s1"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{TOP-95}px"></div>
<div class="top sh">update <b>pagi ini.</b></div>
<div class="ref sh" style="top:{TOP}px"><div class="rh"><b>Duduk dulu,</b> <i>pelangi lewat.</i></div><div class="rs">di bawah ketapang, kursi masih basah</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>06.44 WITA</div></div></body></html>'''
(D / "story_pelangi2_7des.html").write_text(html); print("top", TOP)
