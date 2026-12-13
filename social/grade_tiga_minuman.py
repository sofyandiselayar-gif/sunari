"""Grade "jernih" + crop 9:16 (gelas tengah tepat di tengah frame) -> 2160x3840. Run: python3 social/grade_tiga_minuman.py"""
import pathlib, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
R = pathlib.Path(__file__).resolve().parent.parent
im = ImageOps.exif_transpose(Image.open(R / "assets/photos/resto/green-tea-orange-milk-tea.jpg")).convert("RGB")
cw = 1930; ch = round(cw * 16 / 9); left = 1132 - cw // 2; top = 501   # pusat gelas tengah x=1132
im = im.crop((left, top, left + cw, top + ch))
a = np.asarray(im, float)
lo, hi = np.percentile(a.mean(2), 0.5), np.percentile(a.mean(2), 99.7)
a = np.clip((a - lo) / (hi - lo), 0, 1)
# gaya SunaRi: highlight keemasan (Golden Hour), midtone hangat, hitam tetap pekat (tanpa lift)
L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
hi = np.clip((L - 0.55) / 0.45, 0, 1) ** 1.5
a = a * (1 - 0.12*hi) + np.array([1.0, 0.84, 0.62]) * 0.12*hi * L / np.maximum(L, 1e-3)
a = a * np.array([1.04, 1.0, 0.95])
sh = np.clip((0.30 - L) / 0.30, 0, 1)
a = a * (1 + sh * np.array([0.03, 0.0, -0.03]))                     # bayangan cokelat hangat, tidak diangkat
mx, mn = a.max(2, keepdims=True), a.min(2, keepdims=True); sat = mx - mn
a = L + (a - L) * (1 + 0.22 * (1 - np.clip(sat / 0.6, 0, 1)))        # vibrance: warna pucat dihidupkan
a = np.clip(a, 0, 1)
a = np.clip((a - 0.5) * 1.04 + 0.5, 0, 1)                           # kontras halus
out = ImageEnhance.Color(Image.fromarray((a * 255).astype(np.uint8))).enhance(1.05)
out = out.filter(ImageFilter.UnsharpMask(40, 18, 0)).filter(ImageFilter.UnsharpMask(1.4, 70, 3))
out.resize((2160, 3840), Image.LANCZOS).save(R / "social/story-tiga-minuman/bg.jpg", quality=97, subsampling=0)
print(im.size)
