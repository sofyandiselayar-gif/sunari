"""Ekspor HD: 2160x3840 -> 1080x1920, Lanczos, unsharp ringan; PNG (upload) + JPG q98 4:4:4 (cadangan), sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "tiktok-weekend-6des"; icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(d.glob("*@2x.png")):
    n = f.name.replace("@2x.png", "")
    im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(d / f"tiktok-weekend-6des-{n}.png", icc_profile=icc, optimize=True)
    im.save(d / f"tiktok-weekend-6des-{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True); print(n, im.size)
