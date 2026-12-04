"""Color grading carousel "Sehari di SunaRi" -> assets/photos/graded/hari__*.jpg (foto asli tidak diubah).
Memakai look SunaRi dari grade_senja_cerita.py, resolusi sampai 2600 px, kecerahan diseragamkan antar slide.
Run: python3 social/grade_satu_hari.py"""
from PIL import Image, ImageOps
import numpy as np, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from grade_senja_cerita import rgb2hsv, hsv2rgb
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
def grade(src, s, target=None):
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB"); im.thumbnail((2600, 2600), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    a = np.clip(a * (1 + s * np.array([0.05, 0.0, -0.08])), 0, 1)
    h, sat, v = rgb2hsv(a)
    g = (h > 0.17) & (h < 0.45); h = np.where(g, h - 0.03 * s, h); sat = np.where(g, sat * (1 - 0.15 * s), sat)
    bl = (h > 0.50) & (h < 0.72); sat = np.where(bl, sat * (1 - 0.18 * s), sat)
    o = (h < 0.12) | (h > 0.95); sat = np.where(o, np.clip(sat * (1 + 0.08 * s), 0, 1), sat)
    a = hsv2rgb(h % 1, sat, v)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
    a = a - 0.10 * s * (a - a**2) * (2 * a - 1)
    wh = np.clip((L - 0.55) / 0.45, 0, 1); ws = np.clip((0.40 - L) / 0.40, 0, 1)
    a = a * (1 - 0.12 * s * wh) + np.array([1.0, 0.82, 0.58]) * 0.12 * s * wh
    a = a * (1 - 0.18 * s * ws) + np.array([0x3B, 0x28, 0x19]) / 255 * 0.18 * s * ws
    a = np.clip(a, 0, 1)
    if target:                                   # seragamkan kecerahan rata-rata (gamma), hitam tetap dalam
        m = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]).mean()
        a = a ** (np.log(target) / np.log(m))
    out = R / "graded" / ("hari__" + src.split("/")[-1])
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(out, quality=97, subsampling=0)
    return out.name, im.size
JOBS = [("senja/74-matahari-menyentuh-laut-kapal.jpg", .4, None), ("pantai/02-perahu-nelayan-biru.jpg", .5, .52),
        ("taman/03-taman-dari-teras-bungalow.jpg", .6, .46), ("taman/06-jalan-setapak-kamboja.jpg", .6, .46),
        ("pantai/03-pulau-di-seberang.jpg", .5, .52), ("pantai/04-kursi-santai-bawah-pohon.jpg", .55, .48),
        ("senja/44-dua-kayak-emas-1743.jpg", .35, None), ("senja/77-ayunan-siluet-dekat.jpg", .4, None)]
if __name__ == "__main__":
    for src, s, t in JOBS: print(*grade(src, s, t))
