"""Grading story update senja terbenam (foto 4 Des 2026, 17.57 WITA).
Balance: cakrawala diluruskan (miring 2,5 derajat), bayangan diangkat sedikit agar tidak hitam pekat,
jingga diredam supaya tidak terlalu menyala, highlight matahari ditahan. Run: python3 social/grade_update_terbenam.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib, math
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
src = R / "senja/91-kayak-pulang-matahari-terbenam-1757.jpg"
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
W, H = im.size; th = 2.54
im = im.rotate(-th, resample=Image.BICUBIC)                              # luruskan cakrawala
t = math.radians(th); s = 1 / (math.cos(t) + (H / W) * math.sin(t))
w, h = int(W * s), int(H * s); im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
a = np.asarray(im, float) / 255
L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
ws = np.clip((0.35-L)/0.35, 0, 1); wh = np.clip((L-0.75)/0.25, 0, 1)
a = a + ws**1.5 * np.array([0.085, 0.060, 0.040])                       # angkat bayangan, nuansa cokelat hangat
a = a * (1 - 0.10*wh)                                                    # tahan highlight matahari
a = np.clip(a, 0, 1) ** 0.94                                             # midtone sedikit lebih terang
out = ImageEnhance.Color(Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))).enhance(0.88)
out = ImageEnhance.Contrast(out).enhance(1.03)
out.save(R / "graded/senja__91-kayak-pulang-matahari-terbenam-1757.png")
print(out.size)
