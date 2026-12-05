"""Ekspor HD 3:4: 2160x2880 -> 1080x1440, Lanczos, unsharp ringan; PNG (upload) + JPG q98 4:4:4 (cadangan), sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "story-senja-5des"; icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(d.glob("*-3x4@2x.png")):
    n = f.name.replace("@2x.png", "")
    im = Image.open(f).convert("RGB").resize((1080, 1440), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(d / f"story-senja-5des-{n}.png", icc_profile=icc, optimize=True)
    im.save(d / f"story-senja-5des-{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True); print(n, im.size)
