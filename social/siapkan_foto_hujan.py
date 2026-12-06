"""Foto 'setelah hujan' (upload 6 Des 2026): cakrawala diluruskan, grading SunaRi ringan (suasana mendung tetap segar),
bayangan gelap diangkat, sisi panjang 3000 px. Hasil: assets/photos/hujan/. Duplikat (1001686766) dilewati."""
import math, pathlib
import numpy as np
from PIL import Image, ImageOps
from siapkan_foto_29nov import grade
U = pathlib.Path("/root/.claude/uploads/e742c1fe-1dd5-51bc-b4d0-e841196f6d48")
R = pathlib.Path(__file__).parent.parent / "assets/photos/hujan"; R.mkdir(exist_ok=True)
# (file upload, nama, derajat putar, kekuatan grade, lift bayangan)
JOBS = [("d44888fa", "01-kamboja-merah-muda-berembun", 0, .30, .05),
        ("b4cdef93", "02-daun-basah-dan-pendopo-bertirai", 0, .35, .05),
        ("269cf6d1", "03-ketapang-menaungi-laut-tenang", 0, .35, .08),
        ("d0d3bb3a", "04-bunga-putih-berembun", 0, .30, .05),
        ("a775ed3a", "05-pendopo-menghadap-ketapang-dan-laut", -0.35, .35, .18),
        ("419f73dc", "06-bungalow-rumbia-dan-jalan-setapak", 0, .35, .10),
        ("ed9c7132", "07-bougenvil-dan-kamboja-di-antara-kelapa", 0, .30, .05),
        ("36107904", "08-meja-piknik-di-bawah-pandan-menghadap-pulau", 0, .35, .10),
        ("ca57ab62", "09-pintu-kamar-menuju-teras-laut", 0, .35, .45),
        ("b9ec51f1", "10-air-jernih-dan-kerikil-tepi-pantai", 0, .30, .05),
        ("54ff66f3", "11-meja-kursi-kayu-menghadap-pulau", 0, .35, .08),
        ("a50eeb4f", "12-meja-pendopo-menghadap-laut-dan-pulau", 0, .35, .22)]
for up, name, deg, s, lift in JOBS:
    dst = R / f"{name}.jpg"
    if dst.exists(): continue
    im = ImageOps.exif_transpose(Image.open(U / f"{up}-image.jpg")).convert("RGB")
    if deg:
        W, H = im.size; t = math.radians(abs(deg))
        k = min(W / (W * math.cos(t) + H * math.sin(t)), H / (W * math.sin(t) + H * math.cos(t)))
        w, h = int(W * k), int(H * k); x, y = (W - w) // 2, (H - h) // 2
        im = im.rotate(deg, resample=Image.BICUBIC).crop((x, y, x + w, y + h))
    im.thumbnail((3000, 3000), Image.LANCZOS)
    a = grade(np.asarray(im, np.float32) / 255, s, lift=lift, osat=-0.2)
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(dst, quality=95, subsampling=0)
    print(dst.name, Image.open(dst).size)
