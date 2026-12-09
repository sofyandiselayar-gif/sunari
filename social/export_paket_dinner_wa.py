"""Ekspor katalog WA Paket Dinner: render 2160x2160 -> 1080x1080 (Lanczos + unsharp ringan), PNG sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "paket-dinner-wa"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(d.glob("*@2x.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1080), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=40, threshold=2))
    im.save(d / f.name.replace("@2x", ""), optimize=True, icc_profile=icc)
    f.unlink(); print(f.name.replace("@2x", ""), im.size)
