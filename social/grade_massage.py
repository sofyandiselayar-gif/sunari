"""Grading SunaRi untuk foto pijat (spa): sunari_grade + tirai hijau digeser ke amber hangat + highlight senja (Golden Hour/Coral).
Grading di resolusi asli (736px), lalu diperbesar ke lebar 1080. Foto asli tidak diubah. Run: python3 social/grade_massage.py -> assets/photos/graded/spa__02-pijat-punggung.jpg"""
import pathlib, numpy as np
from PIL import Image, ImageFilter
from sunari_grade import grade_sunari
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
im = grade_sunari(Image.open(R / "spa/02-pijat-punggung.jpg").convert("RGB"))
a = np.asarray(im, float) / 255
L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
r = a[..., 0:1]
g = np.clip((a[..., 1:2] / np.maximum(r, 1e-3) - 0.70) / 0.12, 0, 1) * np.clip((r - 0.06) / 0.08, 0, 1)   # zaitun/hijau (tirai)
warm = np.concatenate([r, r*0.66, r*0.40], 2)                              # amber senja dengan terang yang sama
a = a*(1 - 0.85*g) + warm*0.85*g
hl = np.clip((L - 0.35) / 0.65, 0, 1)
a = a*(1 - 0.10*hl) + np.array([0xFD, 0xB1, 0x5D])/255*0.10*hl*L/np.maximum(L, 1e-3)*1.1   # sentuhan Golden Hour
a = a*np.array([1.03, 1.0, 0.97])                                          # sedikit ke arah Coral
out = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))
out = out.resize((1080, round(out.height * 1080 / out.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 35, 2))   # grading di resolusi asli, lalu diperbesar
out.save(R / "graded/spa__02-pijat-punggung.jpg", quality=95)
print("graded spa/02-pijat-punggung.jpg")
