"""Perkecil render 2x ke ukuran resmi story Instagram 1080x1920 (Lanczos), simpan PNG + JPG sRGB q95 siap upload."""
from PIL import Image, ImageCms
import pathlib, shutil, sys
N = sys.argv[1] if len(sys.argv) > 1 else "pagi"
D = pathlib.Path(__file__).parent / f"{N}-story"; SRC = D / "_2x"
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
for f in sorted(SRC.glob(f"{N}-*.png")):
    im = Image.open(f).convert("RGB").resize((1080, 1920), Image.LANCZOS)
    im.save(D / f.name, optimize=True, icc_profile=icc)
    im.save(D / (f.stem + ".jpg"), quality=95, subsampling=0, optimize=True, icc_profile=icc)
    print(f.stem, im.size)
shutil.rmtree(SRC)
