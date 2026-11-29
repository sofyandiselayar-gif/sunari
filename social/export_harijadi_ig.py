"""Ekspor story siap upload Instagram: 1080x1920 (9:16), JPEG kualitas 95, sRGB, tanpa chroma subsampling.
Dari render 2x (harijadi-story/hires) diperkecil dengan Lanczos + sedikit penajaman -> harijadi-story/ig/"""
import pathlib, sys
from PIL import Image, ImageFilter, ImageCms
H = pathlib.Path(__file__).parent / "harijadi-story"
# argumen "variasi": variasi-hires -> variasi/; tanpa argumen: hires -> ig/
SRC, DST = ("variasi-hires", "variasi") if sys.argv[1:] == ["variasi"] else ("hires", "ig")
out = H / DST; out.mkdir(exist_ok=True)
srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted((H / SRC).glob("*.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=40, threshold=2))
    d = out / (f.stem + ".jpg"); im.save(d, "JPEG", quality=95, subsampling=0, optimize=True, icc_profile=srgb)
    print(d.name, im.size, f"{d.stat().st_size/1e6:.1f} MB")
