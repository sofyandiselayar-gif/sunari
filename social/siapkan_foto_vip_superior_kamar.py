"""Siapkan foto kamar VIP Superior Bungalow (unggahan 7 Des 2026, kedua).
Asli -> assets/photos/vip-superior-bungalow/ (maks 2400 px)
Grading jernih + feed 4:5 (1620x2025) & story 9:16 (1440x2560) -> assets/photos/graded/
Feed & story boleh dari file berbeda (versi tegak asli dipakai untuk story).
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
from sunari_grade import grade_jernih

ROOT = Path(__file__).resolve().parent.parent / "assets/photos"
DIR, GR = ROOT / "vip-superior-bungalow", ROOT / "graded"

# nama, file utama (+feed), (cx, cy) feed, file story, (cx, cy) story
FOTO = [
    ("18-teras-kursi-dan-kamar-terbuka", "1e37eb9f", (0.50, 0.5), "3ed3e562", (0.5, 0.5)),
    ("19-kamar-dari-pintu-geser", "d7500694", (0.50, 0.5), "559365f7", (0.5, 0.5)),
    ("20-tempat-tidur-dan-tangga-loteng", "75fd2047", (0.50, 0.5), "8c741bad", (0.5, 0.5)),
    ("21-kamar-a-frame-utuh", "883fb5b3", (0.50, 0.5), "b3a53de0", (0.5, 0.5)),
]

def load(UP, f):
    im = ImageOps.exif_transpose(Image.open(UP / f"{f}-image.jpg")).convert("RGB")
    im.thumbnail((3000, 3000), Image.LANCZOS)
    return im

def crop(im, ratio, cx, cy):
    W, H = im.size
    w, h = (W, int(W / ratio)) if W / H < ratio else (int(H * ratio), H)
    x = min(max(int(cx * W - w / 2), 0), W - w)
    y = min(max(int(cy * H - h / 2), 0), H - h)
    return im.crop((x, y, x + w, y + h))

def save(im, p, q=97):
    im.save(p, quality=q, subsampling=0, optimize=True)
    print("OK", p.relative_to(ROOT), im.size)

def proses(FOTO, UP):
  for nama, f, fd, fs, st in FOTO:
    im = load(UP, f)
    a = im.copy(); a.thumbnail((2400, 2400), Image.LANCZOS); save(a, DIR / f"{nama}.jpg", 95)
    g = grade_jernih(im)
    gm = g.copy(); gm.thumbnail((2400, 2400), Image.LANCZOS)
    save(gm, GR / f"vip-superior-bungalow__{nama}.jpg")
    save(crop(g, 4 / 5, *fd).resize((1620, 2025), Image.LANCZOS), GR / f"vip-superior-bungalow__{nama}-feed.jpg")
    gs = grade_jernih(load(UP, fs))
    save(crop(gs, 9 / 16, *st).resize((1440, 2560), Image.LANCZOS), GR / f"vip-superior-bungalow__{nama}-story.jpg")

if __name__ == "__main__":
    proses(FOTO, Path(sys.argv[1]))
