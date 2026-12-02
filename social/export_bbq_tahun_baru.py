"""2x PNG -> JPG feed 1080x1350 (Lanczos, unsharp ringan, q95, 4:4:4, sRGB). Run setelah render_bbq_tahun_baru.js."""
import pathlib, sys
from PIL import Image, ImageFilter
D = pathlib.Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else "bbq-tahun-baru")
for f in sorted(D.glob("*@2x.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1350), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=40, threshold=2))
    out = D / f.name.replace("@2x.png", ".jpg")
    im.save(out, quality=95, subsampling=0, icc_profile=None); print(out.name, im.size)
