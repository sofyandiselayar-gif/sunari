"""Menyiapkan foto Pulau Bahuluang (bahuluang/18–21) sebagai bahan konten (TANPA desain/teks).
Foto siang hari yang sudah diedit di Lightroom (biru & hijau sangat jenuh): grading SunaRi versi siang,
toska tetap segar tapi dilembutkan, hijau ke zaitun, sedikit hangat. Cakrawala diukur manual (foto 21 miring 1,6°).
Crop feed/story hanya dibuat bila objek utama muat utuh; foto panorama lain cukup versi utuh (untuk bingkai lanskap).
Hasil -> assets/photos/graded/bahuluang__<nama>{,-feed,-story}.jpg. Run: python3 social/siapkan_foto_bahuluang.py [--preview out.jpg]"""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw
from siapkan_foto_29nov import grade, straighten, box
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
ASLI = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48")

# nama, id asli, sudut (+ = putar berlawanan jarum jam), s, warm, feed (cx,cy,h) atau None, story atau None
JOBS = [
 ("18-berbaring-di-air-toska-pulau-kecil", "97197098", 0.0, .60, .5, (.540, .5, 1), None),   # orang terlalu lebar untuk 9:16
 ("19-memandang-laut-dari-bukit", "bf146e95", 0.0, .65, .5, (.4975, .5, 1), (.4756, .5, 1)),
 ("20-pantai-pasir-putih-dari-atas-tebing", "6b2a6a5c", 0.0, .45, .5, None, None),          # 720 px: terlalu kecil untuk crop
 ("21-duduk-di-pasir-putih-teluk-karang", "f460ab51", 1.6, .50, .5, None, None),            # orang tidak muat utuh di 4:5 / 9:16
]

def out_size(crop_w, ratio):
    w = 1620 if ratio == "feed" and crop_w >= 1620 else 1440 if ratio == "story" and crop_w >= 1440 else 1080
    return (w, round(w * (5 / 4 if ratio == "feed" else 16 / 9)))

def run(preview=None):
    tiles = []
    for name, orig, deg, s, warm, fc, sc in JOBS:
        master = R / "bahuluang" / f"{name}.jpg"; p = ASLI / f"{orig}-image.jpg"
        src = Image.open(p if p.exists() else master).convert("RGB")
        if p.exists() and not master.exists():
            m = src.copy(); m.thumbnail((2400, 2400), Image.LANCZOS); m.save(master, quality=92, optimize=True)
        im = straighten(src, deg)
        if preview and im.width > 1200: im = im.resize((im.width // 3, im.height // 3))
        g = Image.fromarray((np.clip(grade(np.asarray(im, float) / 255, s, 0.0, warm), 0, 1) * 255).astype(np.uint8))
        W, H = g.size
        if preview:
            d = ImageDraw.Draw(g)
            if fc: d.rectangle(box(W, H, 4 / 5, *fc), outline=(255, 60, 60), width=4)
            if sc: d.rectangle(box(W, H, 9 / 16, *sc), outline=(60, 200, 255), width=4)
            t = Image.new("RGB", (W, H * 2 + 6), "white"); t.paste(im, (0, 0)); t.paste(g, (0, H + 6))
            tiles.append(t.resize((700, round(700 * t.height / W)))); continue
        out = R / "graded" / f"bahuluang__{name}"
        full = g.copy(); full.thumbnail((2400, 2400), Image.LANCZOS); full.save(f"{out}.jpg", quality=94, optimize=True)
        for kind, c, ratio in (("feed", fc, 4 / 5), ("story", sc, 9 / 16)):
            if not c: continue
            b = box(W, H, ratio, *c); sz = out_size(b[2] - b[0], kind)
            g.crop(b).resize(sz, Image.LANCZOS).save(f"{out}-{kind}.jpg", quality=94, optimize=True)
            print(name, kind, b, "->", sz)
        print(name, "utuh", full.size, f"lurus {deg:+.1f}°")
    if preview:
        h = max(t.height for t in tiles); c = Image.new("RGB", (700 * len(tiles), h), "white")
        for k, t in enumerate(tiles): c.paste(t, (k * 700, 0))
        c.save(preview, quality=85)

if __name__ == "__main__":
    run(sys.argv[2] if "--preview" in sys.argv else None)
