"""Siapkan foto teras VIP Superior Bungalow (unggahan 7 Des 2026).
Asli -> assets/photos/vip-superior-bungalow/ (maks 2400 px)
Grading jernih + crop feed 4:5 (1620x2025) & story 9:16 (1440x2560) -> assets/photos/graded/
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
from sunari_grade import grade_jernih

UP = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parent.parent / "assets/photos"
DIR, GR = ROOT / "vip-superior-bungalow", ROOT / "graded"

# nama, file unggahan, crop feed (cx, cy[, y_max]), crop story (cx, cy) atau None
FOTO = [
    ("11-teras-kursi-kayu-dan-pagar", "15ca8e16", (0.45, 0.5), (0.36, 0.5)),
    ("12-teras-kursi-dan-lantai-kayu", "d91d2361", (0.42, 0.5), (0.36, 0.5)),
    ("13-tangga-teras-dan-taman-tropis", "74e29db9", (0.50, 0.5), (0.52, 0.5)),
    ("14-teras-palem-dan-langit-biru", "37521d95", (0.55, 0.0, 0.82), None),  # keran kuning di kanan bawah: dibuang
    ("15-tangga-teras-tanaman-dekat", "28bc9d2d", (0.5, 0.62), (0.5, 0.5)),
    ("16-meja-kayu-teras-sudut-rendah", "c745f40c", (0.40, 0.5), (0.34, 0.5)),
    ("17-meja-kayu-teras-vertikal", "157f81bd", (0.5, 0.55), (0.5, 0.5)),
]

def crop(im, ratio, cx, cy, y_max=1.0):
    W, H = im.size
    Hm = int(H * y_max)
    w, h = (W, int(W / ratio)) if W / Hm < ratio else (int(Hm * ratio), Hm)
    x = min(max(int(cx * W - w / 2), 0), W - w)
    y = min(max(int(cy * Hm - h / 2), 0), Hm - h)
    return im.crop((x, y, x + w, y + h))

def save(im, p, q=97):
    im.save(p, quality=q, subsampling=0, optimize=True)
    print("OK", p.relative_to(ROOT), im.size)

for nama, f, fd, st in FOTO:
    im = ImageOps.exif_transpose(Image.open(UP / f"{f}-image.jpg")).convert("RGB")
    a = im.copy(); a.thumbnail((2400, 2400), Image.LANCZOS); save(a, DIR / f"{nama}.jpg", 95)
    im.thumbnail((3000, 3000), Image.LANCZOS)
    g = grade_jernih(im)
    gm = g.copy(); gm.thumbnail((2400, 2400), Image.LANCZOS)
    save(gm, GR / f"vip-superior-bungalow__{nama}.jpg")
    save(crop(g, 4 / 5, *fd).resize((1620, 2025), Image.LANCZOS), GR / f"vip-superior-bungalow__{nama}-feed.jpg")
    if st:
        save(crop(g, 9 / 16, *st).resize((1440, 2560), Image.LANCZOS), GR / f"vip-superior-bungalow__{nama}-story.jpg")
