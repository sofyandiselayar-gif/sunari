"""Ekspor HD 9:16: 2160x3840 -> tepat 1080x1920, Lanczos, unsharp ringan, JPEG q98, 4:4:4, sRGB."""
import pathlib, shutil
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "sunset-desember"; src = d / "_2x"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for mode in ("story", "tiktok"):
    (d / mode).mkdir(exist_ok=True)
    for f in sorted(src.glob(f"{mode}-v-*.png")):
        im = Image.open(f).convert("RGB"); assert im.size == (2160, 3840), (f.name, im.size)
        im = im.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
        im.save(d / mode / f"{mode}-sunset-desember-{f.stem[-2:]}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
shutil.rmtree(src); print("ok")
