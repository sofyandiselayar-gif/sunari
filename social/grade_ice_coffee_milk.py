"""Grade SunaRi + crop 9:16 Ice Coffee Milk -> 2160x3840. Run: python3 social/grade_ice_coffee_milk.py
Mug utuh, gagang + badan di tengah frame (pusat objek x=927, bibir y=1343, dasar y~3599).
Foto diperkecil. Tepi yang kurang diperpanjang (atas/bawah pantulan, kiri/kanan warna tepi, karena
pantulan akan menggandakan gagang), diblur. Background makin blur menjauhi mug (depth-of-field),
jadi tidak ada garis sambungan."""
import pathlib
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = grade_sunari(ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/ice-coffee-milk.jpg")).convert("RGB"))
W, H = im.size; s = 0.700                       # skala foto -> kanvas 2x
CW, CH = round(2160 / s), round(3840 / s)
ox = CW // 2 - 927; oy = round(1660 / s) - 1343  # bibir mug di y=1660 (2x) = 830 (1x)
a = np.asarray(im)
pad = ((oy, CH - H - oy), (ox, CW - W - ox), (0, 0))
v = np.pad(a, (pad[0], (0, 0), (0, 0)), mode="symmetric")
full = np.pad(v, ((0, 0), pad[1], (0, 0)), mode="edge")
b1 = np.asarray(Image.fromarray(full).filter(ImageFilter.GaussianBlur(22)), float)
b2 = np.asarray(Image.fromarray(full).filter(ImageFilter.GaussianBlur(70)), float)

# jarak tiap piksel ke mug (badan + gagang, koordinat foto asli)
Y, X = np.mgrid[0:CH, 0:CW]
def dist(x0, y0, x1, y1):
    dx = np.maximum(np.maximum(x0 + ox - X, 0), X - (x1 + ox))
    dy = np.maximum(np.maximum(y0 + oy - Y, 0), Y - (y1 + oy))
    return np.hypot(dx, dy)
d = np.minimum(dist(490, 1320, 1800, 3640), dist(50, 1580, 520, 3120))
dout = dist(0, 0, W, H)                          # jarak di luar foto asli (0 di dalam)
w = np.clip(1 - (d - 60) / 520, 0, 1) * np.clip(1 - dout / 380, 0, 1)
bl = (1 - w)[..., None]                          # 0 = tajam, 1 = blur penuh, bertingkat
t1 = np.clip(bl * 2, 0, 1); t2 = np.clip(bl * 2 - 1, 0, 1)
res = (full * (1 - t1) + b1 * t1) * (1 - t2) + b2 * t2
out = Image.fromarray(res.astype(np.uint8))
out.resize((2160, 3840), Image.LANCZOS).save(R / "social/story-ice-coffee-milk/bg.jpg", quality=97, subsampling=0)
print((CW, CH), "pad", pad[:2], "dasar mug 1x y:", round((3599 + oy) * s / 2))
