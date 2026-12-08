"""Redam batu karang putih di lantai sekitar bathtub (foto 26) supaya tidak mencuri perhatian.
Lokal saja: hanya piksel terang & kurang jenuh di dalam area lantai yang ditentukan (bathtub & dinding tidak disentuh),
lalu digelapkan dan dihangatkan mendekati warna lantai. Masker dilembutkan agar tidak terlihat bekas edit.
Run: python3 social/redam_batu_putih.py"""
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter
D = Path(__file__).resolve().parent.parent / "assets/photos/sunari-tone"
N = "vip-superior-bungalow__26-bathtub-atap-kaca-dan-palem"
# area lantai berbatu (x0, y0, x1, y1) dalam fraksi gambar
AREA = {"": [(0.22, 0.86, 0.42, 1.0), (0.0, 0.68, 0.26, 0.80)],
        "-feed": [(0.22, 0.86, 0.42, 1.0), (0.0, 0.68, 0.26, 0.80)],
        "-story": [(0.14, 0.82, 0.38, 1.0), (0.0, 0.66, 0.14, 0.76)]}
def redam(im, rects, kuat=1.0):
    a = np.asarray(im).astype(np.float32) / 255
    H, W = a.shape[:2]
    L = a.mean(2); sat = a.max(2) - a.min(2)
    m = np.clip((L - 0.55) / 0.15, 0, 1) * np.clip((0.30 - sat) / 0.12, 0, 1)
    reg = np.zeros((H, W), np.float32)
    for x0, y0, x1, y1 in rects: reg[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 1
    reg = np.asarray(Image.fromarray((reg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W / 60))) / 255
    m = np.asarray(Image.fromarray((m * reg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))) / 255 * kuat
    target = a * np.array([0.70, 0.62, 0.52])  # lebih gelap & hangat, mendekati warna ubin
    out = a * (1 - m[..., None]) + target * m[..., None]
    return Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8)), m
if __name__ == "__main__":
    for k, rects in AREA.items():
        p = D / f"{N}{k}.jpg"; src = D / f"_asli_{N}{k}.jpg"
        if not src.exists(): Image.open(p).save(src, quality=98, subsampling=0)  # simpan versi sebelum diredam
        out, m = redam(Image.open(src).convert("RGB"), rects)
        out.save(p, quality=97, subsampling=0, optimize=True); print("OK", p.name, out.size)
