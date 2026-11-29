"""Paket HD siap upload Instagram Story: Full HD 1080x1920 (9:16), JPG kualitas maksimum (q100, chroma 4:4:4), sRGB.
Sumber: render 2x (2160x3840) dari render_pagi_story.js, diperkecil Lanczos agar teks & foto setajam mungkin.
Usage: node social/render_pagi_story.js pagi && node social/render_pagi_story.js pagi2 && node social/render_pagi_story.js pagi3 && python3 social/export_ig_hd.py"""
from PIL import Image, ImageCms
import pathlib, shutil, zipfile
S = pathlib.Path(__file__).parent; OUT = S / "ig-hd"
SERI = {"pagi": "Pagi-di-SunaRi-1", "pagi2": "Pagi-di-SunaRi-2", "pagi3": "Pagi-di-SunaRi-3"}
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
shutil.rmtree(OUT, ignore_errors=True)
for key, name in SERI.items():
    src = S / f"{key}-story" / "_2x"; dst = OUT / name; dst.mkdir(parents=True)
    for i, f in enumerate(sorted(src.glob(f"{key}-*.png")), 1):
        im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS)
        im.save(dst / f"{name}_{i:02d}.jpg", quality=100, subsampling=0, icc_profile=icc)
    shutil.rmtree(src); print(name, len(list(dst.glob("*.jpg"))))
    with zipfile.ZipFile(OUT / f"{name}_HD.zip", "w", zipfile.ZIP_STORED) as z:
        for f in sorted(dst.glob("*.jpg")): z.write(f, f"{name}/{f.name}")
