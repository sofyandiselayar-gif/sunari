"""Konten "Hujan Siang, Senja Lebih Berwarna": grade SunaRi untuk 7 foto -> assets/photos/sunari-tone/<folder>__<nama>.jpg
Foto senja: grade_sunari(target=0.28) supaya siluet tetap pekat; foto siang: grade_sunari bawaan.
senja/75 punya EXIF orientasi 6: cukup exif_transpose, tanpa putaran tambahan.
Run: python3 social/siapkan_foto_hujan_senja.py"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
from sunari_grade import grade_sunari
P = Path(__file__).resolve().parent.parent / "assets/photos"; T = P / "sunari-tone"
FOTO = [("senja/75-afterglow-dua-sahabat.jpg", 0, 0.28), ("hujan/03-ketapang-menaungi-laut-tenang.jpg", 0, None),
        ("senja/100-dua-kursi-dan-sinar-matahari.jpg", 0, None), ("senja/60-berdua-bawah-payung-kelapa-1753.jpg", 0, 0.28),
        ("senja/37-afterglow-kayak-pelampung-1814.jpg", 0, 0.28), ("pantai/14-awan-merah-muda-dan-perahu-nelayan.jpg", 0, 0.28),
        ("senja/59-makan-senja-payung-1810.jpg", 0, 0.28)]
for rel, rot, tg in FOTO:
    im = ImageOps.exif_transpose(Image.open(P / rel)).convert("RGB")
    if rot: im = im.rotate(rot, expand=True)
    im.thumbnail((3200, 3200), Image.LANCZOS)
    g = grade_sunari(im, target=tg) if tg else grade_sunari(im)
    d = T / rel.replace("/", "__"); g.save(d, quality=97, subsampling=0, optimize=True); print("OK", d.name, g.size)
