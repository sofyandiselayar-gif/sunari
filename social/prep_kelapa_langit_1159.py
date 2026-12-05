"""Persiapan foto (tanpa desain): taman/14-kelapa-langit-biru-kamboja-1159.jpg (5 Des 2026, 11.59 WITA).
Grading SunaRi + crop story 9:16 dan feed 4:5. Run: python3 social/prep_kelapa_langit_1159.py"""
from PIL import Image, ImageEnhance, ImageOps, ImageCms
import numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "assets/photos"
im = ImageOps.exif_transpose(Image.open(R / "taman/14-kelapa-langit-biru-kamboja-1159.jpg")).convert("RGB")
a = np.asarray(im, float) / 255
L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
a = a * np.array([1.05, 1.0, 0.92])                                   # hangat SunaRi
wh = np.clip((L-0.6)/0.4, 0, 1); ws = np.clip((0.35-L)/0.35, 0, 1)
a = a*(1-0.15*wh) + np.array([1.0, 0.86, 0.66])*0.15*wh               # highlight keemasan, tahan silau matahari
a = a + ws**1.5 * np.array([0.05, 0.04, 0.03])                        # angkat bayangan daun sedikit
a = 0.02 + np.clip(a, 0, 1)*0.97
g = ImageEnhance.Color(Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))).enhance(0.86)  # biru & hijau tidak menyala
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
W, H = g.size                                                          # 2252x4000
story = g.crop((0, 0, W, H)).resize((1080, 1920), Image.LANCZOS)        # 9:16 penuh
fh = int(W * 5 / 4); feed = g.crop((0, 300, W, 300 + fh)).resize((1080, 1350), Image.LANCZOS)  # 4:5, mahkota kelapa
for n, x in [("story-9x16", story), ("feed-4x5", feed)]:
    x.save(R / f"siap-pakai/taman14-kelapa-langit-1159-{n}.jpg", quality=98, subsampling=0, icc_profile=icc)
g.save(R / "graded/taman__14-kelapa-langit-biru-kamboja-1159.png")
print("ok")
