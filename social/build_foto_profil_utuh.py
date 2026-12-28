"""Foto profil Instagram: file logo ASLI ditempel utuh, hanya diperkecil proporsional.

Logo tidak diubah sama sekali (huruf, posisi, warna). Ukurannya sebesar mungkin tanpa terpotong lingkaran.
Pakai: python3 social/build_foto_profil_utuh.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "social/profile"
N, ISI = 1080, .95   # logo memenuhi 95% diameter lingkaran


def buat(logo, latar, file):
    im = Image.open(ROOT / "assets" / logo).convert("RGBA")
    y, x = np.nonzero(np.asarray(im)[..., 3] > 40)
    t = np.stack([x, y], 1)[::11].astype(float)
    c = t.mean(0)
    for i in range(3000):   # lingkaran terkecil yang memuat logo
        d = t - c
        c = c + d[(d ** 2).sum(1).argmax()] / (i + 2)
    z = ISI * N / 2 / np.sqrt(((t - c) ** 2).sum(1).max())
    kecil = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
    o = Image.new("RGBA", (N, N), latar)
    o.paste(kecil, (round(N / 2 - c[0] * z), round(N / 2 - c[1] * z)), kecil)
    o = o.convert("RGB")
    o.save(OUT / file)
    return o


hasil = [buat("logo-sunari-color-dark.png", "#5A3E31", "pp-utuh-gelap.png"),
         buat("logo-sunari-color.png", "#FBF4EC", "pp-utuh-terang.png")]
p = Image.new("RGB", (760, 730), "white")
for i, m in enumerate(hasil):
    xx = 20
    for d in (320, 150, 90, 40):
        t = Image.new("L", (d * 4, d * 4))
        ImageDraw.Draw(t).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        p.paste(m.resize((d, d), Image.LANCZOS), (xx, 20 + i * 350 + (320 - d) // 2), t.resize((d, d), Image.LANCZOS))
        xx += d + 40
p.save(OUT / "preview-utuh.png")
