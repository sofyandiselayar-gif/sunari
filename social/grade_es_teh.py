"""Grade SunaRi + crop 9:16 Es Teh & Es Lemon Tea (pasangan mug di tengah) -> 2160x3840. Run: python3 social/grade_es_teh.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/es-teh-lemon-tea.jpg")).convert("RGB")
PB, PR = 300, 120
a = np.pad(np.asarray(im), ((0, PB), (0, 0), (0, 0)), mode="reflect")
a = np.pad(a, ((0, 0), (0, PR), (0, 0)), mode="reflect")
bl = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(45)), float); a = a.astype(float)
H, W = a.shape[:2]
wx = np.clip((np.arange(W) - (W - PR - 20)) / 60.0, 0, 1)[None, :, None]
wy = np.clip((np.arange(H) - (H - PB - 60)) / 140.0, 0, 1)[:, None, None]
w = np.maximum(wx, wy); a = (a * (1 - w) + bl * w).astype(np.uint8)
cw = 2110; ch = round(cw * 16 / 9); cx = 1265; top = 495     # pusat pasangan mug (termasuk gagang) x=1265
im = Image.fromarray(a).crop((cx - cw // 2, top, cx - cw // 2 + cw, top + ch))
grade_sunari(im).resize((2160, 3840), Image.LANCZOS).save(R / "social/story-es-teh/bg.jpg", quality=97, subsampling=0)
print(im.size)
