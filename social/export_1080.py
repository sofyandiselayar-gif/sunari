"""Ekspor PNG retina (2x) -> JPG tepat 1080 px, kualitas tinggi, siap upload Instagram.
Rasio 4:5 -> upload/feed/ (1080x1350) · 9:16 -> upload/story/ (1080x1920) · 1:1 -> upload/feed/ (1080x1080).
Pengaturan HD Instagram (dipakai untuk SEMUA konten: feed, story, reel cover):
  - ukuran tepat sesuai Instagram (lebar 1080 px) agar Instagram tidak mengecilkan/memperbesar ulang;
  - sumber dirender 2x (2160 px) lalu diperkecil dengan LANCZOS + unsharp mask halus (tajam, tanpa halo);
  - JPG quality 98, chroma 4:4:4 (teks & tepi tajam), profil warna sRGB tertanam, tanpa progressive.
Usage: python3 social/export_1080.py [--tanggal 2026-12-04] social/feed-kano.png social/welcome-desember/*.png ...
Dengan --tanggal, file masuk ke upload/<tanggal>/feed|story/ (folder siap posting per hari)."""
import sys, pathlib
from PIL import Image, ImageCms, ImageFilter
OUT = pathlib.Path(__file__).parent / "upload"
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
SIZES = {(4, 5): ((1080, 1350), "feed"), (9, 16): ((1080, 1920), "story"), (1, 1): ((1080, 1080), "feed"), (3, 4): ((1080, 1440), "feed")}
args = sys.argv[1:]; sub = ""
if args[:1] == ["--tanggal"]: sub, args = args[1], args[2:]
for f in map(pathlib.Path, args):
    im = Image.open(f).convert("RGB"); w, h = im.size
    match = next(((sz, d) for (a, b), (sz, d) in SIZES.items() if abs(w * b - h * a) <= max(w, h) * 0.01), None)
    if not match: print("lewati (rasio tidak dikenal):", f, im.size); continue
    size, kind = match
    name = f"{f.parent.name}-{f.stem.split('-')[-1]}" if f.parent.name == "welcome-desember" else f.stem
    dst = OUT / sub / kind / f"{name}.jpg"; dst.parent.mkdir(parents=True, exist_ok=True)
    out = im.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    out.save(dst, "JPEG", quality=98, subsampling=0, optimize=True, icc_profile=SRGB)
    print(f"{dst.relative_to(OUT.parent)}  {size[0]}x{size[1]}  {dst.stat().st_size // 1024} KB")
