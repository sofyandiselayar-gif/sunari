"""Ekspor HD Instagram: 2x render -> ukuran pas (LANCZOS) + unsharp ringan, JPEG q98, chroma 4:4:4, profil sRGB.
Usage: python3 social/export_hd.py <dir_png_2x> <dir_out> <lebar> <tinggi>"""
import sys, pathlib, io
from PIL import Image, ImageFilter, ImageCms
src, dst, W, Hh = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(src.glob("*.png")):
    im = Image.open(f).convert("RGB").resize((W, Hh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    o = dst / (f.stem + ".jpg"); im.save(o, quality=98, subsampling=0, icc_profile=icc, optimize=True); print("HD", o.name, im.size)
