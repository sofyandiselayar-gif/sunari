"""Export HD: 2x PNG -> 1080x1350 (LANCZOS + unsharp ringan), JPG q98 4:4:4 sRGB; slide teks (penutup) juga PNG."""
from PIL import Image, ImageFilter, ImageCms
import pathlib
D = pathlib.Path(__file__).parent / "senja-berdua"; ICC = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted((D / "_2x").glob("*.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 45, 2))
    im.save(D / (f.stem + ".jpg"), quality=98, subsampling=0, icc_profile=ICC)
    if f.stem.endswith("10"): im.save(D / (f.stem + ".png"), icc_profile=ICC)
    print(f.stem, im.size)
