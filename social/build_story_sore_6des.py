"""Story sore 6 Des 2026 (17.00 WITA), resto dibingkai balok gazebo. Grading jernih (standar mulai 6 Des).
Run: python3 social/build_story_sore_6des.py [TOP] && node social/render_story_sore_6des.js && python3 social/export_story_sore_6des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 1615   # 790 menutup kepala tamu di resto; blok turun ke balok kayu gelap di depan
g = "graded/resto__06-resto-bingkai-balok-kamboja-6des-1700.png"
grade_jernih(P / "resto/06-resto-bingkai-balok-kamboja-6des-1700.jpg", cx=.5, warm=.4).save(P / g)
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="s" id="s1"><img class="bg" src="../assets/photos/{g}" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{TOP-95}px"></div>
<div class="top sh">update <b>sore ini.</b></div>
<div class="ref sh" style="top:{TOP}px"><div class="rk">Ide foto</div><div class="rh"><b>Bingkai balok,</b> <i>resto di tengah.</i></div><div class="rs">foto dari gazebo seberang, tamu jadi latar</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>17.00 WITA</div></div></body></html>'''
(D / "story_sore_6des.html").write_text(html); print("top", TOP)
