"""Ekspor HD story Paket Dinner: 2160x3840 -> 1080x1920, Lanczos, unsharp ringan, JPEG q98, 4:4:4, sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "paket-dinner"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for n in ("paket-dinner-1", "paket-dinner-2", "paket-dinner-3"):
    im = Image.open(d / f"{n}@2x.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(d / f"{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
    print(n, im.size)
