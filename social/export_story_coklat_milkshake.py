"""Ekspor HD story: 2160x3840 -> 1080x1920, Lanczos, unsharp ringan, PNG lossless, sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "story-coklat-milkshake"
im = Image.open(d / "story@2x.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
im.save(d / "sunari-coklat-milkshake-story-1080x1920.png", icc_profile=icc, optimize=True)
print(im.size)
