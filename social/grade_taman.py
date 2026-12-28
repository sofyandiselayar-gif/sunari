"""Color grading taman "Pagi Hangat SunaRi" -> assets/photos/graded/taman__*.jpg (foto asli tidak diubah).
Hijau neon diredam tapi tetap segar, biru langit melembut ke arah Ocean Breeze, cahaya -> Sandy Shore, bayangan -> cokelat driftwood.
Run: python3 social/grade_taman.py [nama-file.jpg ...] [--kuat 0-1]"""
from PIL import Image
import numpy as np, pathlib, argparse, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "konten-system/scripts"))
from warna import buka_srgb, simpan
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
LUM = np.array([.299, .587, .114])
LEMBUT = {"13", "14", "18", "22", "24", "25", "29"}                # langit penuh awan: 0.6 agar awan tetap putih
def rgb2hsv(a):
    mx, mn = a.max(-1), a.min(-1); d = mx - mn; e = d + 1e-9; r, g, b = np.moveaxis(a, -1, 0)
    h = np.where(mx == r, ((g - b) / e) % 6, np.where(mx == g, (b - r) / e + 2, (r - g) / e + 4)) * 60
    return h, d / (mx + 1e-9), mx
def hsv2rgb(h, s, v):
    k = lambda n: (n + h / 60) % 6
    return np.stack([v - v * s * np.clip(np.minimum(k(n), 4 - k(n)), 0, 1) for n in (5, 3, 1)], -1)
def pita(h, a, b, halus=18):                                    # bobot rentang hue, tepi halus
    x = np.clip(np.minimum(h - (a - halus), (b + halus) - h) / halus, 0, 1); return x * x * (3 - 2 * x)
def grade(img, s=1.0):
    a0 = np.asarray(img.convert("RGB"), float) / 255
    h, sat, v = rgb2hsv(a0)
    hijau, biru = pita(h, 68, 160), pita(h, 195, 250)
    h = h - 3 * hijau - 5 * biru                               # hijau sedikit lebih hangat, tetap segar
    sat = sat * (1 - .16 * hijau - .26 * biru)
    v = v * (1 + .05 * biru)
    a = np.clip(hsv2rgb(h, np.clip(sat, 0, 1), np.clip(v, 0, 1)), 0, 1)
    L = (a @ LUM)[..., None]
    a = a + .13 * (1 - L) ** 3 * L ** .5                        # angkat bayangan
    a = a - .06 * np.clip((L - .7) / .3, 0, 1) ** 2             # tahan highlight
    a = a * np.array([1.025, 1.005, .975])                       # white balance hangat
    L = np.clip(a @ LUM, 0, 1)[..., None]
    tinta = lambda c: np.array(c) / 255 - (np.array(c) / 255 @ LUM)
    a = a + tinta([230, 200, 155]) * .11 * L ** 1.5             # cahaya -> Sandy Shore
    a = a + tinta([90, 62, 49]) * .12 * (1 - L) ** 2            # bayangan -> cokelat driftwood
    a = .018 + np.clip(a, 0, 1) * .972                          # matte tipis
    return Image.fromarray((np.clip(a0 * (1 - s) + a * s, 0, 1) * 255 + .5).astype(np.uint8))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("nama", nargs="*", default=["32-tangga-batu-ke-pantai.jpg"]); p.add_argument("--kuat", type=float, help="default 1.0, atau 0.6 untuk foto di LEMBUT")
    o = p.parse_args()
    for n in o.nama:
        k = o.kuat if o.kuat is not None else (.6 if n[:2] in LEMBUT else 1.0)
        simpan(grade(buka_srgb(R / "taman" / n), k), R / "graded" / f"taman__{n}"); print(n)
