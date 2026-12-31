"""Story 1 slide, hanya jam, tanggal, lokasi di atas foto dengan warna asli (tanpa koreksi warna/penajaman).
Jalankan dari konten-system/: python3 output/2027-01-01-lokasi-tanggal-jam/build.py
"""
import pathlib, subprocess, sys
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
import warna
subprocess.run(["node", str(H / "render.js")], check=True)
(H / "ig").mkdir(exist_ok=True)
warna.simpan(Image.open(H / "story.png").convert("RGB").resize((1080, 1920), Image.LANCZOS), H / "ig/01.jpg", 95)
