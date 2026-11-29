"""File final story Hari Jadi Selayar ke-421 (dari render 2x v11): IG 1080x1920 (JPG+PNG), QHD 1440x2560, 4K 2160x3840.
Run: python3 social/build_harijadi_variasi.py && node social/render_harijadi_variasi.js && python3 social/export_harijadi_final.py"""
import pathlib, os
from PIL import Image, ImageFilter, ImageCms
H = pathlib.Path(__file__).parent / "harijadi-story"
srgb = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
src = Image.open(H / "variasi-hires/v11.png").convert("RGB")
for (w, h), name, pct in [((1080, 1920), "IG", 40), ((1440, 2560), "QHD_1440x2560", 30), ((2160, 3840), "4K_2160x3840", 0)]:
    im = src if src.size == (w, h) else src.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=pct, threshold=2))
    f = H / f"FINAL_HariJadiSelayar421_{name}.jpg"; im.save(f, "JPEG", quality=95, subsampling=0, optimize=True, icc_profile=srgb)
    if name == "IG": im.save(H / "FINAL_HariJadiSelayar421_IG.png", optimize=True, icc_profile=srgb)
    print(f.name, im.size, f"{os.path.getsize(f)/1e6:.1f} MB")
