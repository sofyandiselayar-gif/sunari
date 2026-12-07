"""Grade SunaRi + crop 9:16 Coklat Milk Shake (gelas di tengah, ruang meja di bawah untuk nama resort) -> 2160x3840.
Run: python3 social/grade_coklat_milkshake.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/coklat-milkshake-2-gelas.jpg")).convert("RGB")
a = np.pad(np.asarray(im), ((0, 300), (160, 10), (0, 0)), mode="reflect")   # perpanjang meja (bawah) & bokeh (kiri) dengan pantulan
# haluskan sambungan pantulan: campur dengan versi blur, transisi bertahap
from PIL import ImageFilter
bl = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(45)), float); a = a.astype(float)
H, W = a.shape[:2]
wx = np.clip(1 - (np.arange(W) - 110) / 130.0, 0, 1)[None, :, None]          # kiri: blur penuh s.d. x=110, asli mulai x=240
wy = np.clip((np.arange(H) - (H - 300 - 60)) / 140.0, 0, 1)[:, None, None]    # bawah: transisi 60 px sebelum sambungan
w = np.maximum(wx, wy)
a = (a * (1 - w) + bl * w).astype(np.uint8)
im = Image.fromarray(a); ox, oy = 160, 0
cw = 2400; ch = round(cw * 16 / 9); cx = 1046 + ox; top = 23 + oy          # pusat gelas x=1046 di foto asli
im = im.crop((cx - cw // 2, top, cx - cw // 2 + cw, top + ch))
grade_sunari(im).resize((2160, 3840), Image.LANCZOS).save(R / "social/story-coklat-milkshake/bg.jpg", quality=97, subsampling=0)
print(im.size)
