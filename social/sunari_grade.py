"""Grade gaya SunaRi "jernih": hitam pekat, highlight keemasan, midtone hangat, vibrance, clarity, detail."""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

def grade_sunari(im):
    a = np.asarray(im.convert("RGB"), float)
    lo, hi = np.percentile(a.mean(2), 0.5), np.percentile(a.mean(2), 99.7)
    a = np.clip((a - lo) / (hi - lo), 0, 1)
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    h = np.clip((L - 0.55) / 0.45, 0, 1) ** 1.5
    a = a * (1 - 0.12*h) + np.array([1.0, 0.84, 0.62]) * 0.12*h * L / np.maximum(L, 1e-3)
    a = a * np.array([1.04, 1.0, 0.95])
    sh = np.clip((0.30 - L) / 0.30, 0, 1)
    a = a * (1 + sh * np.array([0.03, 0.0, -0.03]))
    sat = a.max(2, keepdims=True) - a.min(2, keepdims=True)
    a = np.clip(L + (a - L) * (1 + 0.22 * (1 - np.clip(sat / 0.6, 0, 1))), 0, 1)
    a = np.clip((a - 0.5) * 1.04 + 0.5, 0, 1)
    out = ImageEnhance.Color(Image.fromarray((a * 255).astype(np.uint8))).enhance(1.05)
    return out.filter(ImageFilter.UnsharpMask(40, 18, 0)).filter(ImageFilter.UnsharpMask(1.4, 70, 3))
