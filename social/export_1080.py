"""Ekspor PNG retina (2x) -> JPG tepat 1080 px, kualitas tinggi, siap upload Instagram.
Rasio 4:5 -> upload/feed/ (1080x1350) · 9:16 -> upload/story/ (1080x1920) · 1:1 -> upload/feed/ (1080x1080).
JPG: quality 95, chroma 4:4:4 (teks tetap tajam), profil warna sRGB.
Usage: python3 social/export_1080.py social/feed-kano.png social/welcome-desember/*.png ..."""
import sys, pathlib
from PIL import Image, ImageCms
OUT = pathlib.Path(__file__).parent / "upload"
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
SIZES = {(4, 5): ((1080, 1350), "feed"), (9, 16): ((1080, 1920), "story"), (1, 1): ((1080, 1080), "feed")}
for f in map(pathlib.Path, sys.argv[1:]):
    im = Image.open(f).convert("RGB"); w, h = im.size
    match = next(((sz, d) for (a, b), (sz, d) in SIZES.items() if abs(w * b - h * a) <= max(w, h) * 0.01), None)
    if not match: print("lewati (rasio tidak dikenal):", f, im.size); continue
    size, kind = match
    name = f.stem if f.parent.name == "social" else f"{f.parent.name}-{f.stem.split('-')[-1]}" if f.stem.split('-')[-1].isdigit() else f.stem
    dst = OUT / kind / f"{name}.jpg"; dst.parent.mkdir(parents=True, exist_ok=True)
    im.resize(size, Image.LANCZOS).save(dst, "JPEG", quality=95, subsampling=0, optimize=True, icc_profile=SRGB)
    print(f"{dst.relative_to(OUT.parent)}  {size[0]}x{size[1]}  {dst.stat().st_size // 1024} KB")
