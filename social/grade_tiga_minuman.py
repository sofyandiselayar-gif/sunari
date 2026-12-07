"""Grade "jernih" + crop 9:16 (gelas tengah tepat di tengah frame) -> 2160x3840. Run: python3 social/grade_tiga_minuman.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/green-tea-orange-milk-tea.jpg")).convert("RGB")
cw = 2047; ch = round(cw * 16 / 9); left = 1132 - cw // 2; top = 233   # pusat gelas tengah x=1132
im = im.crop((left, top, left + cw, top + ch))
a = np.asarray(im, float)
lo, hi = np.percentile(a.mean(2), 0.5), np.percentile(a.mean(2), 99.7)
a = np.clip((a - lo) / (hi - lo), 0, 1)
a = np.clip(a * np.array([1.03, 1.0, 0.96]), 0, 1)
out = ImageEnhance.Color(Image.fromarray((a * 255).astype(np.uint8))).enhance(1.06)
out = out.filter(ImageFilter.UnsharpMask(40, 18, 0)).filter(ImageFilter.UnsharpMask(1.4, 70, 3))
out.resize((2160, 3840), Image.LANCZOS).save(R / "social/story-tiga-minuman/bg.jpg", quality=97, subsampling=0)
print(im.size)
