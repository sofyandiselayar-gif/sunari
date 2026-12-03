"""Color grading pagi tema SunaRi -> assets/photos/graded/pagi__*.jpg (crop 9:16, foto asli tidak diubah).
Cahaya pagi lembut: highlight keemasan tipis, bayangan sedikit terangkat, hijau & biru HDR dilembutkan, matte halus.
Run: python3 social/grade_pagi.py"""
from PIL import Image, ImageOps
import numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
def grade(src, fx=0.5, fy=0.5, s=1.0):
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB")
    w, h = im.size; tw = min(w, round(h * 9 / 16)); th = round(tw * 16 / 9)
    if th > h: th = h; tw = round(th * 9 / 16)
    x = round((w - tw) * fx); y = round((h - th) * fy); im = im.crop((x, y, x + tw, y + th))
    if im.height > 2600: im = im.resize((round(2600 * 9 / 16), 2600), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    g = L.mean(-1, keepdims=True)
    a = g + (a - g) * (1 - 0.10*s)                                             # saturasi HDR dilembutkan
    gr = np.clip((a[..., 1:2] - np.maximum(a[..., 0:1], a[..., 2:3])) * 4, 0, 1)
    a = a*(1 - 0.12*s*gr) + (a * np.array([1.04, 0.98, 0.86]))*0.12*s*gr       # hijau sedikit hangat
    a = a * (1 + s*np.array([0.035, 0.012, -0.03]))                            # white balance pagi hangat
    wh = np.clip((L - 0.55) / 0.45, 0, 1)
    a = a*(1 - 0.10*s*wh) + np.array([1.0, 0.93, 0.80])*0.10*s*wh              # highlight keemasan tipis
    sh = np.clip((0.35 - L) / 0.35, 0, 1)
    a = a + 0.06*s*sh * np.array([0.9, 0.8, 0.7])                              # bayangan terangkat hangat
    a = 0.015*s + np.clip(a, 0, 1) * (1 - 0.025*s)                             # matte halus
    out = R / "graded" / ("pagi__" + src.replace("/", "__"))
    Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8)).save(out, quality=96, subsampling=0)
    return out, im.size
# (foto, fokus-x, fokus-y): urutan = 4 → 15 Desember
JOBS = [("pantai/02-perahu-nelayan-biru.jpg", .5, .5), ("taman/05-meja-taman-view-laut-gazebo.jpg", .42, .5),
        ("vip-standard-bungalow/02-teras-view-pantai.jpg", .5, .5), ("taman/06-jalan-setapak-kamboja.jpg", .5, .5),
        ("superior-bungalow/03-teras.jpg", .5, .5), ("pantai/04-kursi-santai-bawah-pohon.jpg", .35, .5),
        ("vip-superior-bungalow/01-eksterior-a-frame.jpg", .3, .5), ("taman/12-meja-taman-portrait.jpg", .5, .5),
        ("family-superior-bungalow/03-teras-sofa.jpg", .45, .5), ("pantai/03-pulau-di-seberang.jpg", .7, .5),
        ("taman/03-taman-dari-teras-bungalow.jpg", .45, .5), ("vip-superior-bungalow/04-kamar-tempat-tidur.jpg", .5, .5)]
if __name__ == "__main__":
    for j in JOBS: print(*grade(*j))
