"""Foto profil Instagram: logo asli diperbesar pada tulisan "SunaRi" + daun kelapa.

"Beach Resort Selayar" dilepas karena tidak terbaca di lingkaran kecil (nama akun sudah menyebutnya).
Pakai: python3 social/build_foto_profil.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "social/profile"
CORAL, DEEP, CREAM, SANDY, DRIFT = "#FF8A5C", "#5A3E31", "#FBF4EC", "#E6C89B", "#A67C64"
CX, CY, R = 538, 392, 490      # lingkaran di koordinat logo-sunari-color.png
N = 1080

im = np.asarray(Image.open(ROOT / "assets/logo-sunari-color.png").convert("RGBA")).astype(int)
r, g, b, a = (im[..., i] for i in range(4))
gelap = (r < 128) & (a > 0)
x = np.arange(im.shape[1])[None, :]
teks = gelap & (x > 900)
coral = (r > 235) & (r - b > 110) & (a > 0) & (x < 900)
huruf = np.asarray(Image.fromarray(np.where(coral & (a > 200), 255, 0).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))) > 0


def topeng(m):
    return Image.fromarray(np.where(m, a, 0).astype("uint8"))


kata = topeng(coral)
daun = topeng((a > 0) & ~coral & ~teks)
# Lanjutkan daun sedikit ke bawah huruf supaya tidak ada celah tipis di sambungannya
daun.paste(255, (0, 0), Image.fromarray(np.where((np.asarray(daun.filter(ImageFilter.MaxFilter(13))) > 128) & huruf, 255, 0).astype("uint8")))
# Tangkai daun yang tadinya tertutup huruf B
ImageDraw.Draw(daun).polygon([(936, 619), (1060, 634), (1060, 655), (936, 637)], fill=255)


def bidang(m):
    k = N * 2
    s = m.crop((CX - R, CY - R, CX + R, CY + R)).resize((k, k), Image.LANCZOS)
    s = s.filter(ImageFilter.GaussianBlur(3)).point(lambda v: max(0, min(255, (v - 128) * 3 + 128)))  # haluskan tepi
    return s.resize((N, N), Image.LANCZOS)


def buat(nama, latar, warna_daun):
    o = Image.new("RGB", (N, N), latar)
    o.paste(Image.new("RGB", (N, N), warna_daun), (0, 0), bidang(daun))
    o.paste(Image.new("RGB", (N, N), CORAL), (0, 0), bidang(kata))
    o.save(OUT / nama)
    return o


hasil = [buat("pp-instagram-gelap.png", DEEP, SANDY), buat("pp-instagram-terang.png", CREAM, DRIFT)]
lama = Image.open(OUT / "pp-e.png").convert("RGB")
# Pratinjau: baris per versi, ukuran profil & ukuran komentar
p = Image.new("RGB", (760, 1080), "white")
for i, m in enumerate([lama, *hasil]):
    xx = 20
    for d in (320, 150, 90, 40):
        t = Image.new("L", (d * 4, d * 4))
        ImageDraw.Draw(t).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        p.paste(m.resize((d, d), Image.LANCZOS), (xx, 20 + i * 355 + (320 - d) // 2), t.resize((d, d), Image.LANCZOS))
        xx += d + 40
p.save(OUT / "preview-instagram.png")
