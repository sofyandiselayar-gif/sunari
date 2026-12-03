"""Ekspor HD feed: 2160x2700 -> tepat 1080x1350, Lanczos, unsharp ringan, JPEG q98, 4:4:4, sRGB. Hapus PNG 2x sesudahnya."""
import pathlib, shutil
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "sunset-desember"; src = d / "_2x"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(src.glob("sd-*.png")):
    im = Image.open(f).convert("RGB"); assert im.size == (2160, 2700), (f.name, im.size)
    im = im.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    im.save(d / f"sunset-desember-{f.stem[3:]}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
shutil.rmtree(src); print(sorted(p.name for p in d.glob("*.jpg")))
