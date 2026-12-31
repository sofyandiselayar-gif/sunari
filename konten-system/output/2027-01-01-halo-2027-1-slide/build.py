"""Story 1 slide "2027, mulai dengan duduk dulu". Jalankan dari konten-system/ (setelah build.py versi 6 frame):
  python3 output/2027-01-01-halo-2027-1-slide/build.py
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
s1 = s1.replace('src="edit/', f'src="../{A.name}/edit/').replace("Selamat tahun baru dari SunaRi", "Selamat tahun baru")
s1 = s1.replace('<div class="txt sh"', '<img class="logo" style="left:708px;top:365px;width:300px" src="../../../assets/logo-sunari-color-dark.png" alt=""><div class="txt sh"', 1)
(H / "story.html").write_text(kepala + s1 + "\n</body></html>")
(H / "render.js").write_text((A / "render.js").read_text().replace(A.name, H.name))
subprocess.run(["node", str(H / "render.js"), "2"], check=True)
(H / "ig").mkdir(exist_ok=True)
im = Image.open(H / "png/story_01.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
warna.simpan(warna.pertajam(im, .5), H / "ig/01.jpg", 95)
