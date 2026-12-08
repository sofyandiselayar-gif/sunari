"""Grade "jernih" SunaRi (aturan user 2026-12-06): hitam pekat tanpa bayangan diangkat, putih bersih,
hangat tipis, warna sedikit lebih hidup, clarity, lalu penajaman detail halus.
Pakai: from sunari_grade import grade_jernih; grade_jernih(Image) -> Image"""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

def grade_jernih(im, warm=1.0, color=1.06):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    lo, hi = np.percentile(L, 0.5), np.percentile(L, 99.7)
    a = np.clip((a - lo) / max(hi - lo, 1e-3), 0, 1)                      # titik hitam & putih
    a = np.clip(a * (1 + 0.03 * warm * np.array([1.0, 0.0, -1.2])), 0, 1)  # hangat tipis
    out = Image.fromarray((a * 255 + 0.5).astype(np.uint8))
    out = ImageEnhance.Color(out).enhance(color)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=0))   # clarity
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3))  # detail


def grade_sunari(im, strength=1.0, target=0.46):
    """Grade tema SunaRi "Sunset Beach" (user 2026-12-08: "Color grading sesuai tema sunari dan buat estetik").
    Dasar tetap jernih: titik hitam/putih dari persentil, bayangan tidak diangkat jadi abu-abu.
    Di atasnya: keseimbangan putih hangat golden hour, terang menengah diseimbangkan ke target
    (gamma, hitam tetap 0) supaya satu seri sama terangnya, sorotan krem-peach (Golden Hour / Shell Cream),
    bayangan bernuansa driftwood, hijau ke zaitun hangat, biru dilembutkan ke Ocean Breeze,
    cahaya lembut (glow) di sorotan, clarity ringan dan penajaman halus."""
    s = strength
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    lo, hi = np.percentile(L, 0.5), np.percentile(L, 99.7)
    a = np.clip((a - lo) / max(hi - lo, 1e-3), 0, 1)
    a = np.clip(a * (1 + s * np.array([0.06, 0.02, -0.10])), 0, 1)          # putih hangat
    L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    m = float(np.median(L))
    if m < target:                                                         # terangkan tengah saja
        g = np.log(target) / np.log(max(m, 1e-3))
        a = a ** max(g, 0.62)
    a = np.clip(a + 0.08 * a * (1 - a) * (2 * a - 1), 0, 1)               # kurva S lembut
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
    wh = np.clip((L - 0.55) / 0.45, 0, 1) ** 1.3
    ws = np.clip(L / 0.3, 0, 1) * np.clip((0.6 - L) / 0.4, 0, 1)           # nol di hitam murni
    a = a + s * wh * 0.12 * (np.array([253, 222, 186]) / 255 - 0.86)       # sorotan krem-peach
    a = a + s * ws * 0.14 * (np.array([166, 118, 92]) / 255 - 0.45)        # bayangan driftwood
    a = np.clip(a, 0, 1)
    img = Image.fromarray((a * 255 + 0.5).astype(np.uint8))
    hsv = np.asarray(img.convert("HSV")).astype(np.float32)
    h, sat = hsv[..., 0], hsv[..., 1]
    green = np.exp(-((h - 75) / 22) ** 2)
    blue = np.exp(-((h - 145) / 18) ** 2)
    hsv[..., 0] = h - s * 8 * green
    hsv[..., 1] = sat * (1 - s * 0.12 * green - s * 0.22 * blue)
    out = Image.fromarray(np.clip(hsv, 0, 255).astype(np.uint8), "HSV").convert("RGB")
    # glow lembut di sorotan
    b = np.asarray(out).astype(np.float32) / 255
    Lb = (0.299 * b[..., 0] + 0.587 * b[..., 1] + 0.114 * b[..., 2])[..., None]
    hl = Image.fromarray((np.clip((Lb - 0.7) / 0.3, 0, 1) * b * 255).astype(np.uint8))
    r = max(6, int(max(out.size) / 90))
    gl = np.asarray(hl.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
    b = 1 - (1 - b) * (1 - 0.22 * s * gl)
    out = Image.fromarray((np.clip(b, 0, 1) * 255 + 0.5).astype(np.uint8))
    out = ImageEnhance.Color(out).enhance(1 + 0.04 * s)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=12, threshold=0))
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=3))
