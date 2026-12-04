"""Grading SunaRi untuk story update ayunan (foto 4 Des 2026, 17.30 WITA).
Run: python3 social/grade_update_taman.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
src = R / "aktivitas/09-staf-bantu-naik-ayunan-raksasa-1730.jpg"
a = np.asarray(ImageOps.exif_transpose(Image.open(src)).convert("RGB"), float) / 255
L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
a = a * np.array([1.05, 1.0, 0.93])                                   # white balance hangat
wh = np.clip((L-0.45)/0.55, 0, 1); ws = np.clip((0.42-L)/0.42, 0, 1)
a = a*(1-0.20*wh) + np.array([1.0, 0.82, 0.58])*0.20*wh               # highlight keemasan
a = a*(1-0.16*ws) + np.array([0x3B, 0x28, 0x19])/255*0.16*ws           # bayangan cokelat Driftwood Deep
a = 0.03 + np.clip(a, 0, 1)*0.95                                       # fade lembut
out = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
out = ImageEnhance.Color(out).enhance(0.88)                            # hijau tidak terlalu menyala
out.save(R / "graded/aktivitas__09-staf-bantu-naik-ayunan-raksasa-1730.png")  # lossless, tanpa kompresi ganda
print(out.size)
