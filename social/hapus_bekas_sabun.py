"""Hapus bekas sabun putih di kayu sekitar bathtub (foto 26): bibir bathtub, panel kayu, dek lantai.
Cara: kenali kayu (oranye jenuh), tutup celah kecil di dalamnya (closing) supaya noda pucat ikut masuk area kayu,
lalu warna noda diganti warna kayu di sekitarnya, tekstur terang-gelap tetap dipertahankan.
Bathtub, dinding krem, dan batu tidak tersentuh. Sumber: versi _asli_ (sebelum edit apa pun).
Run: python3 social/hapus_bekas_sabun.py"""
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter
D = Path(__file__).resolve().parent.parent / "assets/photos/sunari-tone"
N = "vip-superior-bungalow__26-bathtub-atap-kaca-dan-palem"
Y0 = {"": 0.60, "-feed": 0.60, "-story": 0.58}  # hanya area bathtub ke bawah

def blur(x, r):  # blur float lewat 16-bit "I;16" tidak didukung; pakai skala 0..65535 di mode "I" via dua kanal 8-bit
    x = np.clip(x, 0, 1); hi = (x * 255).astype(np.uint8); lo = ((x * 255 - hi) * 255).astype(np.uint8)
    f = lambda c: np.asarray(Image.fromarray(c).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
    return (f(hi) + f(lo) / 255) / 255
def morph(m, size, op): return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(op(size))) > 127

def bersihkan(im, y0):
    a = np.asarray(im).astype(np.float32) / 255; H, W = a.shape[:2]
    mx, mn = a.max(2), a.min(2); s = (mx - mn) / np.maximum(mx, 1e-4); v = mx
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hue = (np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) + 360) % 360
    wood = (hue > 6) & (hue < 31) & (s > 0.46) & (v > 0.22)
    wood[: int(y0 * H)] = False
    w = wood.astype(np.float32)
    dens = blur(w, W / 160)  # proporsi kayu di sekitar piksel: noda di tengah kayu tinggi, ubin/batu/bathtub rendah
    pucat_oranye = (hue > 4) & (hue < 32) & (s < 0.46) & (dens > 0.36)
    putih = (s < 0.12) & (dens > 0.5)
    noda = ~wood & (v > 0.33) & (pucat_oranye | putih)
    noda[: int(y0 * H)] = False
    # kayu yang masih berwarna tapi pucat (lapisan sabun tipis): bobot sebagian
    tipis = wood & (dens > 0.5) & (s < 0.66) & (v > 0.33)
    tipis[: int(y0 * H)] = False
    bobot = np.maximum(noda.astype(np.float32), tipis * np.clip((0.66 - s) / 0.2, 0, 1))
    w = (wood & (s > 0.6)).astype(np.float32)  # warna acuan: kayu sehat yang jenuh
    rr = W / 90
    lok = np.stack([blur(a[..., c] * w, rr) for c in range(3)], 2) / np.maximum(blur(w, rr), 1e-3)[..., None]
    Lp, Ll = a.mean(2), lok.mean(2)
    baru = lok * np.clip(Lp / np.maximum(Ll, 1e-3), 0.8, 1.04)[..., None]
    acuan = blur(w, W / 60)  # hanya koreksi bila ada kayu sehat cukup dekat (cegah bercak di ubin bayangan)
    bobot = bobot * np.clip((acuan - 0.12) / 0.15, 0, 1) * (lok.sum(2) > 0.3)
    m = blur(bobot, 1.5)[..., None]
    return Image.fromarray((np.clip(a * (1 - m) + baru * m, 0, 1) * 255 + .5).astype(np.uint8)), bobot > 0.3

if __name__ == "__main__":
    for k, y0 in Y0.items():
        src = D / f"_asli_{N}{k}.jpg"; dst = D / f"{N}{k}.jpg"
        out, noda = bersihkan(Image.open(src).convert("RGB"), y0)
        out.save(dst, quality=97, subsampling=0, optimize=True); print("OK", dst.name, out.size, f"{noda.mean()*100:.2f}% piksel")
        Image.fromarray((noda * 255).astype(np.uint8)).save(f"/tmp/claude-0/-home-user-sunari/e742c1fe-1dd5-51bc-b4d0-e841196f6d48/scratchpad/noda{k}.png")
