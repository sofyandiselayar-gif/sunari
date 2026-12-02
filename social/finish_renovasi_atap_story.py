"""2x PNG -> JPG 1080x1920 siap upload (Lanczos, unsharp ringan, q95, 4:4:4, sRGB)."""
from PIL import Image, ImageFilter
import pathlib
D = pathlib.Path(__file__).resolve().parent / "renovasi-atap-story"
for f in sorted(D.glob("*@2x.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    out = D / f.name.replace("@2x.png", ".jpg"); im.save(out, quality=95, subsampling=0, optimize=True); print(out.name, im.size)
