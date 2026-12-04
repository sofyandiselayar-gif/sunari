"""Ekspor HD Instagram story: 2160x3840 -> 1080x1920, Lanczos, unsharp ringan, JPEG q98, 4:4:4, sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "story-update-terbenam"
im = Image.open(d / "story-update-terbenam@2x.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
im.save(d / "story-update-terbenam.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
print(im.size)
# Versi PNG lossless (rekomendasi upload story: foto + teks, tanpa artefak kompresi di sekitar huruf)
im.save(d / "story-update-terbenam.png", icc_profile=icc, optimize=True)
