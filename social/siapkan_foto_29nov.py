"""Menyiapkan foto tim 29 Nov 2026 sebagai bahan konten (TANPA desain/teks):
  1. Meluruskan cakrawala (sudut diukur manual pada file asli 4000x3000), lalu memotong tepi miring.
  2. Color grading tema SunaRi (resep sama dengan social/grade_senja_cerita.py: highlight keemasan,
     bayangan cokelat Driftwood Deep, hijau ke zaitun, biru dilembutkan, hitam sedikit terangkat) + atur eksposur.
  3. Crop siap pakai: feed 4:5 (1620x2025) & story 9:16 (1440x2560), objek utama di posisi terbaik.
Hasil -> assets/photos/graded/<folder>__<nama>{,-feed,-story}.jpg. Foto di assets/photos/ tidak diubah.
Sumber: file asli resolusi penuh bila ada (ASLI), jika tidak memakai salinan 2400 px di repo.
Run: python3 social/siapkan_foto_29nov.py [--preview]"""
import sys, math, pathlib
import numpy as np
from PIL import Image, ImageDraw
from grade_senja_cerita import rgb2hsv, hsv2rgb
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
ASLI = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48")
FEED, STORY = (1620, 2025), (1440, 2560)

def grade(a, s, lift=0.0, warm=1.0, osat=1.0):
    """a: float RGB 0..1. s = kekuatan look SunaRi, lift = angkat eksposur bayangan/midtone,
    warm = faktor white balance hangat, osat = faktor penguat jingga (negatif = jingga/kulit diredam untuk foto yang sudah terlalu oranye)."""
    if lift:
        a = 1 - (1 - a) ** (1 + lift)                                          # angkat bayangan & midtone, highlight aman
    a = np.clip(a * (1 + s * warm * np.array([0.05, 0.0, -0.10])), 0, 1)        # white balance hangat
    h, sat, v = rgb2hsv(a)
    g = (h > 0.17) & (h < 0.45); h = np.where(g, h - 0.035 * s, h); sat = np.where(g, sat * (1 - 0.22 * s), sat)
    bl = (h > 0.50) & (h < 0.72); sat = np.where(bl, sat * (1 - 0.30 * s), sat)
    o = (h < 0.12) | (h > 0.95); sat = np.where(o, np.clip(sat * (1 + 0.08 * s * osat), 0, 1), sat)
    a = hsv2rgb(h % 1, sat, v)
    L = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])[..., None]
    a = a - 0.10 * s * (a - a ** 2) * (2 * a - 1)                               # S-curve lembut
    wh = np.clip((L - 0.55) / 0.45, 0, 1); ws = np.clip((0.40 - L) / 0.40, 0, 1)
    a = a * (1 - 0.14 * s * wh) + np.array([1.0, 0.82, 0.58]) * 0.14 * s * wh
    a = a * (1 - 0.22 * s * ws) + np.array([0x3B, 0x28, 0x19]) / 255 * 0.22 * s * ws
    return 0.025 * s + np.clip(a, 0, 1) * (1 - 0.04 * s)

def straighten(im, deg):
    if not deg: return im
    W, H = im.size; t = math.radians(abs(deg))
    k = min(W / (W * math.cos(t) + H * math.sin(t)), H / (W * math.sin(t) + H * math.cos(t)))
    r = im.rotate(deg, resample=Image.BICUBIC)
    w, h = int(W * k), int(H * k); x, y = (W - w) // 2, (H - h) // 2
    return r.crop((x, y, x + w, y + h))

def box(W, H, ratio, cx, cy, hf):
    """Kotak crop rasio w/h, tinggi = hf*H, berpusat di (cx, cy) (fraksi), dijaga di dalam gambar."""
    h = H * hf; w = h * ratio
    if w > W: w = W; h = w / ratio
    x = min(max(cx * W - w / 2, 0), W - w); y = min(max(cy * H - h / 2, 0), H - h)
    return tuple(map(round, (x, y, x + w, y + h)))

# file repo, file asli, sudut (derajat, + = putar berlawanan jarum jam), kekuatan look, lift eksposur,
# feed (cx, cy, tinggi), story (cx, cy, tinggi)
JOBS = [
 ("pantai/06-sirip-di-laut-tamu-memotret-1748.jpg", "dc7f875c", 0.0, 1.0, 0.00, (0.70, .5, 1.0), (0.80, .5, 1.0)),
 ("pantai/07-sore-kano-dan-tamu-1750.jpg", "a7ea84dc", 0.0, 0.9, 0.04, (0.42, .5, 1.0), (0.50, .5, 1.0)),
 ("senja/85-dua-kursi-santai-bawah-ketapang-1750.jpg", "ba4ef36b", -2.92, 0.55, 0.08, (0.33, .5, 1.0), (0.27, .5, 1.0)),
 ("senja/86-senja-dibingkai-ketapang-pasangan-1751.jpg", "e4013d57", -2.31, 0.50, 0.12, (0.42, .425, .85), (0.30, .43, .86)),
 ("senja/87-pasangan-kano-kelapa-muda-1751.jpg", "91a93fb0", -3.12, 0.60, 0.05, (0.43, .5, 1.0), (0.28, .5, 1.0)),
 ("senja/88-langit-luas-kano-di-air-1751.jpg", "7255e6a2", -2.60, 0.90, 0.03, (0.34, .5, 1.0), (0.235, .5, 1.0)),
 ("senja/89-dua-tamu-dan-anak-tepi-pantai-1751.jpg", "02027675", -1.15, 0.50, 0.08, (0.30, .5, 1.0), (0.43, .5, 1.0)),
 ("senja/90-dua-pemuda-menatap-senja-1756.jpg", "3184dc8f", 1.18, 0.40, 0.10, (0.35, .5, 1.0), (0.18, .5, 1.0)),
 ("senja/91-meja-kopi-menghadap-senja-1757.jpg", "7a17b00d", 0.0, 0.40, 0.06, (0.45, .5, 1.0), (0.42, .5, 1.0)),
]

def run(preview=False):
    sheets = []
    for src, orig, deg, s, lift, fc, sc in JOBS:
        p = ASLI / f"{orig}-image.jpg"
        im = Image.open(p if p.exists() else R / src).convert("RGB")
        if preview: im = im.resize((im.width // 4, im.height // 4))
        im = straighten(im, deg)
        im = Image.fromarray((np.clip(grade(np.asarray(im, float) / 255, s, lift), 0, 1) * 255).astype(np.uint8))
        W, H = im.size; fb = box(W, H, 4 / 5, *fc); sb = box(W, H, 9 / 16, *sc)
        name = src.replace("/", "__")[:-4]
        if preview:
            d = ImageDraw.Draw(im); d.rectangle(fb, outline=(255, 60, 60), width=4); d.rectangle(sb, outline=(60, 200, 255), width=4)
            sheets.append(im.resize((640, round(640 * H / W)))); continue
        full = im.copy(); full.thumbnail((2400, 2400), Image.LANCZOS)
        full.save(R / "graded" / f"{name}.jpg", quality=94, optimize=True)
        im.crop(fb).resize(FEED, Image.LANCZOS).save(R / "graded" / f"{name}-feed.jpg", quality=94, optimize=True)
        im.crop(sb).resize(STORY, Image.LANCZOS).save(R / "graded" / f"{name}-story.jpg", quality=94, optimize=True)
        print(name, f"lurus {deg:+.2f}°", "feed", fb, "story", sb, "dari", "asli" if p.exists() else "repo")
    if preview:
        c = Image.new("RGB", (1920, 480 * 3), "white")
        for k, s_ in enumerate(sheets): c.paste(s_, ((k % 3) * 640, (k // 3) * 480))
        c.save(sys.argv[2] if len(sys.argv) > 2 else "preview.jpg", quality=85)

if __name__ == "__main__":
    run("--preview" in sys.argv)
