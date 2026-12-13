"""Grade SunaRi + crop 9:16 Coffee Milk (cangkir+lepek di tengah) -> 2160x3840. Run: python3 social/grade_coffee_milk.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/coffee-milk.jpg")).convert("RGB")
PT, PL = 120, 120
a = np.pad(np.asarray(im), ((PT, 0), (PL, 0), (0, 0)), mode="reflect")
bl = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(45)), float); a = a.astype(float)
H, W = a.shape[:2]
wx = np.clip(1 - (np.arange(W) - PL + 20) / 80.0, 0, 1)[None, :, None]
wy = np.clip(1 - (np.arange(H) - PT + 20) / 80.0, 0, 1)[:, None, None]
w = np.maximum(wx, wy); a = (a * (1 - w) + bl * w).astype(np.uint8)
cw = 2300; ch = round(cw * 16 / 9); cx = 1048 + PL; top = -100 + PT   # pusat lepek x=1048 di foto asli
im = Image.fromarray(a).crop((cx - cw // 2, top, cx - cw // 2 + cw, top + ch))
grade_sunari(im).resize((2160, 3840), Image.LANCZOS).save(R / "social/story-coffee-milk/bg.jpg", quality=97, subsampling=0)
print(im.size)
