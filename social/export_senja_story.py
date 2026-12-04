"""Ekspor HD Instagram: PNG 2x -> JPG 1080x1920, Lanczos + unsharp ringan, kualitas 98, chroma 4:4:4, profil sRGB.
Run: python3 social/export_senja_story.py"""
from PIL import Image, ImageCms, ImageFilter
import pathlib, io
D = pathlib.Path(__file__).resolve().parent / "senja-story"; O = D / "upload"; O.mkdir(exist_ok=True)
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(D.glob("*.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(O / (f.stem + ".jpg"), quality=98, subsampling=0, icc_profile=icc, optimize=True)
    print(O / (f.stem + ".jpg"))
