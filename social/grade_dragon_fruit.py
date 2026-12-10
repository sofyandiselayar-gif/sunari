"""Grade SunaRi + crop 9:16 Dragon Fruit Juice -> 2160x3840.
Gelas utuh di tengah (pusat x=1052, bibir y=1335, dasar y~3530). Foto diperkecil; tepi yang kurang
diperpanjang dengan pantulan, diblur, lalu dicampur halus. Run: python3 social/grade_dragon_fruit.py"""
import pathlib
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = grade_sunari(ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/dragon-fruit-juice.jpg")).convert("RGB"))
W, H = im.size; s = 0.756                      # skala foto -> kanvas 2x
CW, CH = round(2160 / s), round(3840 / s)
ox = CW // 2 - 1052; oy = round(1580 / s) - 1335  # bibir gelas di y=1580 (2x) = 790 (1x)
a = np.asarray(im)
pad = ((oy, CH - H - oy), (ox, CW - W - ox), (0, 0))
ext = Image.fromarray(np.pad(a, pad, mode="symmetric")).filter(ImageFilter.GaussianBlur(30))
m = np.zeros((CH, CW)); f = 140
yy = np.clip(np.minimum(np.arange(CH) - oy, oy + H - np.arange(CH)) / f, 0, 1)
xx = np.clip(np.minimum(np.arange(CW) - ox, ox + W - np.arange(CW)) / f, 0, 1)
m = Image.fromarray((np.outer(yy, xx) * 255).astype(np.uint8))
sharp = Image.fromarray(np.pad(a, pad, mode="symmetric"))
out = Image.composite(sharp, ext, m)
out.resize((2160, 3840), Image.LANCZOS).save(R / "social/story-dragon-fruit/bg.jpg", quality=97, subsampling=0)
print((CW, CH), "pad", pad[:2], "dasar gelas 1x y:", round((3530 + oy) * s / 2))
