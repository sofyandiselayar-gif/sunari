"""Story 1 slide "Pagi pertama 2027". Jalankan dari konten-system/ (setelah build.py versi 6 frame):
  python3 output/2027-01-01-pagi-pertama-1-slide/build.py
"""
import pathlib, re, subprocess, sys
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]; A = H.parent / "2027-01-01-halo-2027-story"
sys.path.insert(0, str(KS / "scripts"))
import warna
t = (A / "story.html").read_text()
kepala = t[:t.index('<div class="s " id="s01"')]
s1 = re.search(r'<div class="s " id="s01">.*?(?=\n<div class="s cream")', t, re.S).group(0)
s1 = s1.replace('src="edit/', f'src="../{A.name}/edit/')
s1 = re.sub(r'<div class="txt sh".*?</h2></div>', """<img class="logo" style="left:64px;top:240px;width:300px" src="../../../assets/logo-sunari-color-dark.png" alt="">
<div class="txt sh" style="top:412px"><div class="kick">1 Januari · Pantai Sunari</div>
<h1 style="font-size:152px;margin:6px 0 0 -6px;white-space:nowrap">Pagi pertama</h1><h2 style="font-size:88px;margin-top:4px">di tahun 2027</h2></div>""", s1, flags=re.S)
s1 = re.sub(r'<div class="note sh".*?</svg>', "", s1, flags=re.S)  # tanpa catatan & panah
s1 = re.sub(r"rgba\(25,13,6,\.05\) 43%.*?64%\)", "rgba(25,13,6,0) 44%)", s1)  # laut tidak digelapkan
(H / "story.html").write_text(kepala + s1 + "\n</body></html>")
(H / "render.js").write_text((A / "render.js").read_text().replace(A.name, H.name))
subprocess.run(["node", str(H / "render.js"), "2"], check=True)
(H / "ig").mkdir(exist_ok=True)
im = Image.open(H / "png/story_01.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
warna.simpan(warna.pertajam(im, .5), H / "ig/01.jpg", 95)
