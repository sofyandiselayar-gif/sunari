"""Story 1 slide, model rona teal + teks tebal-tipis. Jalankan dari konten-system/
(setelah build.py versi 6 frame, yang membuat foto di edit/):
  python3 output/2027-01-01-pagi-pertama-teal/build.py
"""
import pathlib, subprocess, sys
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
import warna
subprocess.run(["node", str(H / "render.js")], check=True)
(H / "ig").mkdir(exist_ok=True)
im = Image.open(H / "story.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
warna.simpan(warna.pertajam(im, .4), H / "ig/01.jpg", 95)
