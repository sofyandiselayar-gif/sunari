"""Story siang 5 Des 2026 #2 (12.18 WITA), layout referensi & aturan balance seri senja 4 Des.
Run: python3 social/prep_jalan_batu_1218.py && python3 social/build_story_jalan_batu_5des.py && node social/render_story_jalan_batu_5des.js && python3 social/export_story_jalan_batu_5des.py"""
import re, pathlib, sys
D = pathlib.Path(__file__).resolve().parent
CSS = re.search(r'CSS = """(.*?)"""', (D / "build_story_senja_4des.py").read_text(), re.S).group(1)
TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 790
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="s" id="s1"><img class="bg" src="../assets/photos/graded/taman__15-jalan-batu-titian-pondok-1218.png" alt="">
<div class="vt"></div><div class="vb"></div><div class="rg" style="top:{TOP-95}px"></div>
<div class="top sh">update <b>siang ini.</b></div>
<div class="ref sh" style="top:{TOP}px"><div class="rk">Ide foto</div><div class="rh"><b>Jongkok rendah,</b> <i>ikuti batunya.</i></div><div class="rs">lensa sejajar batu pertama</div></div>
<div class="ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>12.18 WITA</div></div></body></html>'''
(D / "story_jalan_batu_5des.html").write_text(html); print("top", TOP)
