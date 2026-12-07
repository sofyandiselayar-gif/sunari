"""Grade "jernih" foto Coklat Milk Shake -> crop 9:16 2160x3840 untuk story. Run: python3 social/grade_coklat_milkshake.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/coklat-milkshake-2-gelas.jpg")).convert("RGB")
# crop 9:16 dengan gelas tepat di tengah horizontal (pusat gelas x~1046 di foto 2250 px)
cw = 2083; ch = round(cw * 16 / 9); left = 1046 - cw // 2; top = 262
im = im.crop((left, top, left + cw, top + ch))
a = np.asarray(im, float)
lo, hi = np.percentile(a.mean(2), 0.5), np.percentile(a.mean(2), 99.7)
a = np.clip((a - lo) / (hi - lo), 0, 1)                      # hitam pekat, putih bersih
a = np.clip(a * np.array([1.03, 1.0, 0.96]), 0, 1)          # hangat tipis
out = Image.fromarray((a * 255).astype(np.uint8))
out = ImageEnhance.Color(out).enhance(1.06)
out = out.filter(ImageFilter.UnsharpMask(40, 18, 0))         # clarity
out = out.filter(ImageFilter.UnsharpMask(1.4, 70, 3))        # detail
out.resize((2160, 3840), Image.LANCZOS).save(R / "social/story-coklat-milkshake/bg.jpg", quality=97, subsampling=0)
print(im.size)
