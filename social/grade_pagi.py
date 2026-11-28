"""Color grading pagi tema SunaRi -> assets/photos/graded/pagi__*.jpg (foto asli tidak diubah).
Biru laut dilembutkan ke Ocean Breeze, cahaya hangat Golden Hour, bayangan cokelat lembut, matte halus.
Run: python3 social/grade_pagi.py"""
from PIL import Image, ImageOps
import numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
def grade(src, out, s=1.0, crop_bottom=0.0):
    im = ImageOps.exif_transpose(Image.open(R / src)).convert("RGB")
    if crop_bottom:  # buang cap tanggal/watermark di bawah
        im = im.crop((0, 0, im.width, int(im.height * (1 - crop_bottom))))
    im.thumbnail((3200, 3200), Image.LANCZOS)  # resolusi tinggi agar tajam di 1080x1920
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = a * (1 + s*np.array([0.05, 0.02, -0.05]))                       # white balance hangat
    hi = np.clip((L - 0.55) / 0.45, 0, 1)
    a = a*(1 - 0.18*s*hi) + np.array([1.0, 0.86, 0.66])*0.18*s*hi       # highlight keemasan (golden hour)
    ws = np.clip((0.30 - L) / 0.30, 0, 1)
    a = a*(1 - 0.22*s*ws) + np.array([0x4A, 0x32, 0x28])/255*0.22*s*ws  # bayangan cokelat lembut
    g = a.mean(-1, keepdims=True); a = g + (a - g) * (1 - 0.10*s)       # saturasi sedikit turun, kalem
    a = 0.025*s + np.clip(a, 0, 1) * (1 - 0.03*s)                       # matte halus
    Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8)).save(R / "graded" / out, quality=95)
JOBS = [("pantai/01-nelayan-pagi.jpg", "pagi__01-nelayan-pagi.jpg", 1.0, 0.09),
        ("pantai/02-perahu-nelayan-biru.jpg", "pagi__02-perahu-nelayan-biru.jpg", 1.0, 0),
        ("pantai/03-pulau-di-seberang.jpg", "pagi__03-pulau-di-seberang.jpg", 1.0, 0),
        ("taman/06-jalan-setapak-kamboja.jpg", "pagi__06-jalan-setapak-kamboja.jpg", .8, 0),
        ("taman/12-meja-taman-portrait.jpg", "pagi__12-meja-taman-portrait.jpg", .8, 0),
        ("pantai/04-kursi-santai-bawah-pohon.jpg", "pagi__04-kursi-santai.jpg", .8, 0),
        ("taman/03-taman-dari-teras-bungalow.jpg", "pagi__03-taman-dari-teras.jpg", .8, 0),
        ("taman/05-meja-taman-view-laut-gazebo.jpg", "pagi__05-meja-taman-view-laut.jpg", .8, 0)]
if __name__ == "__main__":
    for j in JOBS: grade(*j); print(j[1])
