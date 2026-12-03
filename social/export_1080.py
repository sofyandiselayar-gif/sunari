"""Ekspor PNG retina (2x) -> file HD siap upload (ATURAN PERMANEN KUALITAS GAMBAR).

Ukuran & rasio (sisi terpendek selalu 1080 px):
  4:5  -> feed/   1080 x 1350  (IG Feed)
  9:16 -> story/  1080 x 1920  (IG Story, TikTok, WA Story)
  1:1  -> feed/   1080 x 1080  ·  3:4 -> feed/ 1080 x 1440
Bila platform tidak disebut, desain dibuat dalam DUA versi: 4:5 dan 9:16.

Format:
  - desain grafis / berteks (bawaan)  -> PNG (tanpa kompresi lossy)
  - foto tanpa teks (--foto)          -> JPG kualitas maksimal (100, chroma 4:4:4)
  Keduanya ruang warna sRGB (profil tertanam).

Proses: sumber dirender 2x (2160 px), diperkecil LANCZOS + unsharp mask halus (tajam, tanpa halo).
Sumber yang lebih kecil dari ukuran target ditolak (tidak pernah memperbesar gambar).
Setiap file dicetak dengan ukuran dan rasionya.

Usage: python3 social/export_1080.py [--tanggal 2026-12-04] [--foto] file1.png file2.png ...
Dengan --tanggal, file masuk ke upload/<tanggal>/feed|story/ (folder siap posting per hari)."""
import sys, pathlib
from PIL import Image, ImageCms, ImageFilter

OUT = pathlib.Path(__file__).parent / "upload"
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
SIZES = {(4, 5): ((1080, 1350), "feed"), (9, 16): ((1080, 1920), "story"),
         (1, 1): ((1080, 1080), "feed"), (3, 4): ((1080, 1440), "feed")}

args = sys.argv[1:]; sub = ""; foto = False
while args and args[0].startswith("--"):
    if args[0] == "--tanggal": sub, args = args[1], args[2:]
    elif args[0] == "--foto": foto, args = True, args[1:]
    else: sys.exit(f"opsi tidak dikenal: {args[0]}")

gagal = 0
for f in map(pathlib.Path, args):
    im = Image.open(f).convert("RGB"); w, h = im.size
    match = next(((sz, d, f"{a}:{b}") for (a, b), (sz, d) in SIZES.items()
                  if abs(w * b - h * a) <= max(w, h) * 0.01), None)
    if not match: print("GAGAL (rasio tidak dikenal):", f, im.size); gagal += 1; continue
    size, kind, ratio = match
    if w < size[0] or h < size[1]:
        print(f"GAGAL (sumber {w}x{h} lebih kecil dari {size[0]}x{size[1]}, tidak diperbesar): {f}"); gagal += 1; continue
    name = f"{f.parent.name}-{f.stem.split('-')[-1]}" if f.parent.name == "welcome-desember" else f.stem
    dst = OUT / sub / kind / f"{name}.{'jpg' if foto else 'png'}"; dst.parent.mkdir(parents=True, exist_ok=True)
    out = im.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    if foto: out.save(dst, "JPEG", quality=100, subsampling=0, optimize=True, icc_profile=SRGB)
    else: out.save(dst, "PNG", optimize=True, icc_profile=SRGB)
    # cek sebelum dikirim: ukuran & rasio tepat, sisi terpendek >= 1080
    chk = Image.open(dst); ok = chk.size == size and min(chk.size) >= 1080
    gagal += not ok
    print(f"{'OK ' if ok else 'GAGAL'} {dst.relative_to(OUT.parent)}  {chk.size[0]}x{chk.size[1]} px · {ratio} · "
          f"{'JPG q100' if foto else 'PNG'} sRGB · {dst.stat().st_size // 1024} KB")
sys.exit(1 if gagal else 0)
