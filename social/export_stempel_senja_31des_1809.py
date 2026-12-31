"""Ekspor HD 2x -> 1080 px, Lanczos, unsharp ringan; PNG + JPG q98 4:4:4 sRGB. EXIF: tanggal/jam (31 Des 2026 18.09 +08:00) dan lokasi."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "stempel-senja-31des-1809"; icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(d.glob("*@2x.png")):
    n = f.name.replace("@2x.png", ""); src = Image.open(f).convert("RGB")
    im = src.resize((1080, src.height // 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    ex = Image.Exif(); ex[306] = "2026:12:31 18:09:36"; ex[270] = "SunaRi Beach Resort, Selayar, Sulawesi Selatan"
    ix = ex.get_ifd(0x8769); ix[36867] = ix[36868] = "2026:12:31 18:09:36"; ix[36881] = "+08:00"
    im.save(d / f"stempel-senja-31des-1809-{n}.png", icc_profile=icc, optimize=True, exif=ex)
    im.save(d / f"stempel-senja-31des-1809-{n}.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True, exif=ex); print(n, im.size)
