"""Menyiapkan foto sesi busana adat (19 Jun 2023, 17.22–17.33) sebagai bahan konten (TANPA desain/teks).
Foto sudah tegak (tiang & garis laut dicek: miring <= 0,5°), jadi tidak diputar.
Foto asal sudah diedit di Lightroom (sangat hangat & jenuh), jadi grading SunaRi dibuat ringan:
jingga/kulit tidak ditambah (osat <= 0), biru langit dilembutkan, hijau ke zaitun, bayangan cokelat.
Hasil -> assets/photos/graded/baju-adat__<nama>{,-feed,-story}.jpg (utuh 2400 px, feed 4:5, story 9:16).
Run: python3 social/siapkan_foto_baju_adat.py [--preview out.jpg]"""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw
from siapkan_foto_29nov import grade, box
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
ASLI = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48")
FEED, STORY = (1620, 2025), (1440, 2560)

def size_for(crop_w, target, base):
    """Ukuran keluaran tanpa memperbesar: target bila crop cukup lebar, jika tidak ukuran Instagram 1080 px."""
    return target if crop_w >= target[0] else base

# nama file, id asli, s (kekuatan look), lift, warm, osat, feed (cx, cy, tinggi), story (cx, cy, tinggi)
JOBS = [
 ("01-bergandengan-di-tebing-karang-1722", "1ad3d4f5", .70, .00, .3, -1.0, (.5, .645, 1), (.5, .5, 1)),
 ("02-salam-di-depan-tebing-karang-1723", "a3846cc1", .45, .00, .2, -1.0, (.5, .505, 1), (.5, .5, 1)),
 ("03-duduk-di-batu-karang-pandan-1724", "f11b04c0", .85, .00, .2, -2.0, (.5, .62, 1), (.5, .5, 1)),
 ("04-berlutut-menggenggam-tangan-1725", "487c4730", .70, .00, .3, -1.0, (.5, .605, 1), (.5, .5, 1)),
 ("05-berdiri-di-pantai-pasir-putih-1726", "5ebca527", .75, .00, 1.0, 1.0, (.5, .65, 1), (.5, .5, 1)),
 ("06-duduk-di-tangga-bungalow-1730", "dc14dce6", .50, .04, .0, -2.5, (.5, .52, 1), (.5, .5, 1)),
 ("07-kecup-kening-depan-pintu-1731", "f9f361ae", .50, .04, .0, -2.5, (.5, .48, 1), (.5, .5, 1)),
 ("08-mahkota-emas-di-bawah-atap-a-frame-1732", "3204ffe8", .52, .03, .0, -2.5, (.5, .53, 1), (.5, .5, 1)),
 ("09-saling-menatap-di-teras-1733", "d59e206e", .50, .04, .0, -2.5, (.5, .45, 1), (.5, .5, 1)),
 ("10-senyum-di-teras-a-frame-1733", "90a72823", .50, .04, .0, -2.5, (.5, .45, 1), (.5, .5, 1)),
]

def run(preview=None):
    tiles = []
    for name, orig, s, lift, warm, osat, fc, sc in JOBS:
        master = R / "baju-adat" / f"{name}.jpg"; p = ASLI / f"{orig}-image.jpg"
        src = Image.open(p if p.exists() else master).convert("RGB")
        if p.exists() and not master.exists():                       # salinan repo: maks. 2400 px, tanpa EXIF
            m = src.copy(); m.thumbnail((2400, 2400), Image.LANCZOS); m.save(master, quality=92, optimize=True)
        im = src.resize((src.width // 5, src.height // 5)) if preview else src
        g = Image.fromarray((np.clip(grade(np.asarray(im, float) / 255, s, lift, warm, osat), 0, 1) * 255).astype(np.uint8))
        W, H = g.size; fb = box(W, H, 4 / 5, *fc); sb = box(W, H, 9 / 16, *sc)
        if preview:
            before = im.copy(); d = ImageDraw.Draw(g); d.rectangle(fb, outline=(255, 60, 60), width=3)
            t = Image.new("RGB", (W * 2 + 6, H), "white"); t.paste(before, (0, 0)); t.paste(g, (W + 6, 0))
            tiles.append(t.resize((540, round(540 * H / (W * 2 + 6))))); continue
        out = R / "graded" / f"baju-adat__{name}"
        full = g.copy(); full.thumbnail((2400, 2400), Image.LANCZOS); full.save(f"{out}.jpg", quality=94, optimize=True)
        fs = size_for(fb[2] - fb[0], FEED, (1080, 1350)); ss = size_for(sb[2] - sb[0], STORY, (1080, 1920))
        g.crop(fb).resize(fs, Image.LANCZOS).save(f"{out}-feed.jpg", quality=94, optimize=True)
        g.crop(sb).resize(ss, Image.LANCZOS).save(f"{out}-story.jpg", quality=94, optimize=True)
        print(name, "feed", fb, fs, "story", sb, ss, "dari", "asli" if p.exists() else "repo")
    if preview:
        h = max(t.height for t in tiles); c = Image.new("RGB", (540 * 5, h * 2), "white")
        for k, t in enumerate(tiles): c.paste(t, ((k % 5) * 540, (k // 5) * h))
        c.save(preview, quality=85)

if __name__ == "__main__":
    run(sys.argv[2] if "--preview" in sys.argv else None)
