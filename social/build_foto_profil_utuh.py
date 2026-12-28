"""Foto profil Instagram dengan logo LENGKAP (SunaRi + Beach Resort Selayar + daun utuh), tidak terpotong.

- pp-utuh-*: logo asli, dibesarkan sampai tepat memenuhi lingkaran.
- pp-susun-*: unsur logo asli yang sama, "SunaRi" dibesarkan di atas daun supaya terbaca di ukuran kecil.
Pakai: python3 social/build_foto_profil_utuh.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "social/profile"
CORAL, DEEP, CREAM, SANDY, DRIFT = "#FF8A5C", "#5A3E31", "#FBF4EC", "#E6C89B", "#A67C64"
N, K = 1080, 2160

src = Image.open(ROOT / "assets/logo-sunari-color.png").convert("RGBA")
im = np.asarray(src).astype(int)
r, g, b, a = (im[..., i] for i in range(4))
X, Y = np.meshgrid(np.arange(im.shape[1]), np.arange(im.shape[0]))
buka = lambda m, k: np.asarray(Image.fromarray(np.where(m, 255, 0).astype("uint8")).filter(
    ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k + 2))) > 0
coral = (r > 235) & (r - b > 110) & (a > 0) & (X < 900)
gelap = (r < 128) & (a > 0)
teks = gelap & (X > 915) & buka(gelap & (X > 915) & (Y < 690), 5)   # tanpa bintik gelap di ujung daun


def topeng(m):
    return Image.fromarray(np.where(m, a, 0).astype("uint8"))


kata, nama = topeng(coral), topeng(teks)
daun = topeng((a > 0) & ~coral & ~teks)
# Sambung tangkai daun di balik huruf
kecil = daun.resize((daun.width // 4, daun.height // 4), Image.LANCZOS)   # 1/4 ukuran supaya cepat
kecil = kecil.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.MinFilter(17))
tutup = np.asarray(kecil.resize(daun.size, Image.BICUBIC)) > 128
inti = Image.fromarray(np.where(buka(coral & (a > 200), 5), 255, 0).astype("uint8"))   # badan huruf saja, tanpa bintik tepi
inti = np.asarray(inti.filter(ImageFilter.MaxFilter(5))) > 0
daun_penuh = daun.copy()
daun_penuh.paste(255, (0, 0), Image.fromarray(np.where(tutup & inti, 255, 0).astype("uint8")))


def lapis(m, skala, x, y):
    """Topeng m diperbesar; titik (0,0) sumber jatuh di (x, y) kanvas 2160."""
    k = 2160
    t = m.transform((k, k), Image.AFFINE, (1 / skala, 0, -x / skala, 0, 1 / skala, -y / skala), Image.BICUBIC)
    t = t.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: max(0, min(255, (v - 128) * 2 + 128)))
    return t.resize((N, N), Image.LANCZOS)


def lingkar(titik):
    """Lingkaran terkecil (pendekatan) yang memuat semua titik."""
    c = titik.mean(0)
    for i in range(4000):
        d = titik - c
        j = (d ** 2).sum(1).argmax()
        c = c + d[j] / (i + 2)
    return c, np.sqrt(((titik - c) ** 2).sum(1).max())


def titik(m, s=1, x=0, y=0):
    yy, xx = np.nonzero(np.asarray(m) > 128)
    return np.stack([xx[::7] * s + x, yy[::7] * s + y], 1).astype(float)


def gambar(file, latar, w_daun, w_nama, susunan, isi=.95):
    """susunan: [(topeng, warna, skala, x, y)] dalam koordinat bebas; dipaskan ke lingkaran."""
    c, rad = lingkar(np.concatenate([titik(m, s, x, y) for m, _, s, x, y in susunan]))
    z = isi * K / 2 / rad
    o = Image.new("RGB", (N, N), latar)
    w = {"daun": w_daun, "nama": w_nama, "kata": CORAL}
    for m, wn, s, x, y in susunan:
        o.paste(Image.new("RGB", (N, N), w[wn]), (0, 0), lapis(m, s * z, (x - c[0]) * z + K / 2, (y - c[1]) * z + K / 2))
    o.save(OUT / file)
    return o


UTUH = [(daun, "daun", 1, 0, 0), (nama, "nama", 1, 0, 0), (kata, "kata", 1, 0, 0)]
SUSUN = [(daun_penuh, "daun", 1, 0, 0), (nama, "nama", 1, 0, 0), (kata, "kata", 2.05, 0, -835)]
hasil = [gambar("pp-utuh-gelap.png", DEEP, SANDY, CREAM, UTUH), gambar("pp-utuh-terang.png", CREAM, DRIFT, DEEP, UTUH),
         gambar("pp-susun-gelap.png", DEEP, SANDY, CREAM, SUSUN), gambar("pp-susun-terang.png", CREAM, DRIFT, DEEP, SUSUN)]
p = Image.new("RGB", (760, 1430), "white")
for i, m in enumerate(hasil):
    xx = 20
    for d in (320, 150, 90, 40):
        t = Image.new("L", (d * 4, d * 4))
        ImageDraw.Draw(t).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        p.paste(m.resize((d, d), Image.LANCZOS), (xx, 20 + i * 350 + (320 - d) // 2), t.resize((d, d), Image.LANCZOS))
        xx += d + 40
p.save(OUT / "preview-utuh.png")
