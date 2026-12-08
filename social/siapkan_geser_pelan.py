"""Ide "Geser Pelan-pelan": carousel menyambung 6 slide (foto saja, tanpa teks) dari kamar ke senja.
Foto grade SunaRi -> assets/photos/sunari-tone/<folder>__<nama>.jpg
Kanvas 2x (12960x2700, krem SunaRi), foto melintasi batas slide supaya terasa menyambung saat digeser.
Hasil: social/geser-pelan/foto-cek/geser-pelan-0N.jpg (1080x1350, 4:5, JPG q100 sRGB) + strip pratinjau.
Run: python3 social/siapkan_geser_pelan.py"""
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageCms, ImageFilter
sys.path.insert(0, str(Path(__file__).parent))
from sunari_grade import grade_sunari
R = Path(__file__).resolve().parent.parent; P = R / "assets/photos"; T = P / "sunari-tone"
OUT = R / "social/geser-pelan/foto-cek"; OUT.mkdir(parents=True, exist_ok=True)
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
K = 2; W, H = 6480 * K, 1350 * K; BG = (247, 239, 230)
# file, (x, y, w, h) di kanvas 1x, titik fokus (cx, cy)
FOTO = [
    ("vip-superior-bungalow/13-tangga-teras-dan-taman-tropis.jpg", (70, 360, 1200, 900), (0.5, 0.5)),
    ("taman/06-jalan-setapak-kamboja.jpg", (1340, 110, 1040, 780), (0.45, 0.55)),
    ("taman/05-meja-taman-view-laut-gazebo.jpg", (2440, 380, 880, 660), (0.42, 0.55)),
    ("pantai/04-kursi-santai-bawah-pohon.jpg", (3390, 110, 740, 987), (0.5, 0.55)),
    ("senja/55-taman-bougenvil-kelapa-1748.jpg", (4170, 75, 900, 1200), (0.5, 0.62)),
    ("senja/85-dua-kursi-santai-bawah-ketapang-1750.jpg", (5320, 0, 1160, 1350), (0.32, 0.5)),
]
def tone(rel):
    dst = T / rel.replace("/", "__")
    if not dst.exists():
        im = ImageOps.exif_transpose(Image.open(P / rel)).convert("RGB"); im.thumbnail((3200, 3200), Image.LANCZOS)
        g = grade_sunari(im); g.save(dst, quality=97, subsampling=0, optimize=True); print("grade", dst.name, g.size)
    return Image.open(dst)
def isi(im, w, h, cx, cy):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(int(cx * im.width - w / 2), 0), im.width - w); y = min(max(int(cy * im.height - h / 2), 0), im.height - h)
    return im.crop((x, y, x + w, y + h))
kan = Image.new("RGB", (W, H), BG)
for rel, (x, y, w, h), (cx, cy) in FOTO:
    im = tone(rel)
    if min(im.size) < min(w, h) * K * 0.75: print("PERINGATAN resolusi rendah:", rel, im.size)
    kan.paste(isi(im, w * K, h * K, cx, cy), (x * K, y * K))
kan.save(OUT.parent / "kanvas-2x.jpg", quality=95, subsampling=0, icc_profile=SRGB)  # latar untuk desain feed
for i in range(6):
    sl = kan.crop((i * 1080 * K, 0, (i + 1) * 1080 * K, H)).resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 45, 2))
    p = OUT / f"geser-pelan-0{i+1}.jpg"; sl.save(p, quality=100, subsampling=0, icc_profile=SRGB); print("OK", p.relative_to(R), sl.size)
pv = kan.resize((W // 6, H // 6), Image.LANCZOS)
from PIL import ImageDraw
d = ImageDraw.Draw(pv)
for i in range(1, 6): d.line([(i * 180 * K // 1, 0), (i * 180 * K, pv.height)], fill=(200, 60, 40), width=1)
pv.save(OUT / "PRATINJAU-STRIP.jpg", quality=92); print("strip", pv.size)
