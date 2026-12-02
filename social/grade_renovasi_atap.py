"""Color grading tema SunaRi untuk foto renovasi atap resto -> assets/photos/graded/renovasi__*.jpg (asli tidak diubah).
Hangat keemasan, bayangan cokelat, langit tetap biru lembut. Run: python3 social/grade_renovasi_atap.py"""
from PIL import Image, ImageEnhance, ImageOps
import numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
SRC = R / "resto/renovasi-atap"
def grade(p, s=0.8):
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); im.thumbnail((2600, 2600), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = a * (1 + s*np.array([0.05, 0.01, -0.07]))                           # white balance hangat
    wh = np.clip((L-0.5)/0.5, 0, 1); ws = np.clip((0.40-L)/0.40, 0, 1)
    a = a*(1-0.14*s*wh) + np.array([1.0, 0.86, 0.66])*0.14*s*wh             # highlight keemasan lembut
    a = a*(1-0.22*s*ws) + np.array([0x3B, 0x28, 0x19])/255*0.22*s*ws         # bayangan cokelat
    a = 0.015 + np.clip(a, 0, 1)*0.975                                       # fade tipis
    out = ImageEnhance.Color(Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))).enhance(0.96)
    out.save(R / "graded" / ("renovasi__" + p.name), quality=95, subsampling=0)
if __name__ == "__main__":
    for p in sorted(SRC.glob("*.jpg")): grade(p); print(p.name)
