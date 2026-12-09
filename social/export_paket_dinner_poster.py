"""Ekspor Paket Dinner 1 gambar: render 2160x3840 -> Full HD 1080x1920 (Lanczos + unsharp ringan), PNG & JPG q98 4:4:4 sRGB."""
import pathlib
from PIL import Image, ImageFilter, ImageCms
d = pathlib.Path(__file__).parent / "paket-dinner"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
im = Image.open(d / "poster@2x.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
im.save(d / "SunaRi_Paket_Dinner_FullHD.png", optimize=True, icc_profile=icc)
im.save(d / "SunaRi_Paket_Dinner_FullHD.jpg", quality=98, subsampling=0, icc_profile=icc, optimize=True)
(d / "poster@2x.png").unlink()
print(im.size)
