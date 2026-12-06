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
