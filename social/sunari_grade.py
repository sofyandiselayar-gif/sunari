"""Grading SunaRi standar mulai 6 Des 2026: versi "jernih" (permintaan: "Untuk selanjutnya buat lebih jernih").
Hitam pekat (tanpa angkat bayangan), warna sedikit lebih hidup, clarity + ketajaman detail.
Pakai: from sunari_grade import grade_jernih; grade_jernih(path, rot=0, cx=.5, warm=.5, ratio=(9, 16)).save(...)"""
from PIL import Image, ImageEnhance, ImageOps, ImageFilter
import numpy as np, math


def grade_jernih(path, rot=0.0, cx=0.5, warm=0.5, ratio=(9, 16)):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if rot:                                                              # luruskan cakrawala, potong tepi kosong
        W, H = im.size; t = math.radians(abs(rot)); s = 1 / (math.cos(t) + max(W/H, H/W) * math.sin(t))
        im = im.rotate(rot, resample=Image.BICUBIC); w, h = int(W*s), int(H*s)
        im = im.crop(((W-w)//2, (H-h)//2, (W-w)//2 + w, (H-h)//2 + h))
    W, H = im.size; rw, rh = ratio; tw = int(H * rw / rh)
    if tw < W:                                                           # potong rasio, tanpa memperbesar
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); im = im.crop((x0, 0, x0 + tw, H))
    else:
        th = int(W * rh / rw); y0 = (H - th)//2; im = im.crop((0, y0, W, y0 + th))
    a = np.asarray(im, float) / 255
    a = a * (1 + warm*np.array([0.02, 0.0, -0.03]))                      # hangat SunaRi, ringan
    lo, hi = np.percentile(a.mean(2), [0.5, 99.7]); a = np.clip((a - lo) / (hi - lo), 0, 1)
    out = ImageEnhance.Color(Image.fromarray((a*255).astype(np.uint8))).enhance(1.06)
    out = out.filter(ImageFilter.UnsharpMask(radius=40, percent=18, threshold=0))    # clarity
    return out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3))  # detail tajam


def crop_asli(path, cx=0.5, ratio=(9, 16)):
    """Warna asli foto (tanpa grading): hanya putar EXIF + potong rasio. Dipakai bila diminta "colorgrading dari foto asli"."""
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    W, H = im.size; rw, rh = ratio; tw = int(H * rw / rh)
    if tw < W:
        x0 = int(min(max(cx*W - tw/2, 0), W - tw)); return im.crop((x0, 0, x0 + tw, H))
    th = int(W * rh / rw); y0 = (H - th)//2; return im.crop((0, y0, W, y0 + th))
