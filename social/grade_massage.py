"""Grading SunaRi untuk foto pijat (spa): sunari_grade + warna zaitun/hijau digeser ke amber hangat + highlight senja (Golden Hour/Coral).
Grading di resolusi asli, lalu diperbesar. Foto asli tidak diubah.
Run: python3 social/grade_massage.py -> assets/photos/graded/spa__*.jpg"""
import pathlib, numpy as np
from PIL import Image, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"

def grade(src, width=None, height=None):
    im = grade_sunari(Image.open(R / "spa" / src).convert("RGB"))
    a = np.asarray(im, float) / 255
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    r, gch, b = a[..., 0:1], a[..., 1:2], a[..., 2:3]
    olive = np.clip((gch / np.maximum(r, 1e-3) - 0.70) / 0.12, 0, 1) * np.clip((r - 0.06) / 0.08, 0, 1) \
        * np.clip(((gch - b) / np.maximum(a.max(2, keepdims=True), 1e-3) - 0.20) / 0.12, 0, 1)   # zaitun (bukan putih/abu netral)
    warm = np.concatenate([r, r*0.66, r*0.40], 2)                              # amber senja dengan terang yang sama
    a = a*(1 - 0.85*olive) + warm*0.85*olive
    hl = np.clip((L - 0.35) / 0.65, 0, 1)
    a = a*(1 - 0.10*hl) + np.array([0xFD, 0xB1, 0x5D])/255*0.10*hl*L/np.maximum(L, 1e-3)*1.1   # sentuhan Golden Hour
    a = a*np.array([1.03, 1.0, 0.97])                                          # sedikit ke arah Coral
    out = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
    size = (width, round(out.height*width/out.width)) if width else (round(out.width*height/out.height), height)
    out = out.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 35, 2))
    out.save(R / "graded" / ("spa__" + src), quality=95)
    print("graded", src, out.size)

grade("02-pijat-punggung.jpg", width=1080)      # story + sampul WA
for f in ["03-pijat-kaki.jpg", "04-pijat-kepala.jpg", "05-pijat-tangan.jpg"]:
    grade(f, height=1200)                        # slide WA setengah lebar, tinggi 1080
