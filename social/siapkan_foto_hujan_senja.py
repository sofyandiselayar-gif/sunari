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
FOTO = [("senja/145-rombongan-di-meja-bawah-payung-1755.jpg", 0, 0.28), ("hujan/11-meja-kursi-kayu-menghadap-pulau.jpg", 0, None),
        ("senja/123-dua-orang-dan-kayak-di-air-surut-1754.jpg", 0, 0.28), ("senja/134-tamu-di-bawah-payung-matahari-kanan-1749.jpg", 0, 0.28),
        ("senja/120-kayak-di-laut-merah-muda-1822.jpg", 0, 0.28), ("senja/155-dua-tamu-di-meja-lampu-gantung-matahari-kanan-1754.jpg", 0, 0.28),
        ("senja/133-deretan-kelapa-ayunan-dan-matahari-b-1748.jpg", 0, 0.28),
        # foto story
        ("senja/128-berdua-di-bawah-payung-dan-kelapa-1756.jpg", 0, 0.28), ("senja/103-dua-orang-di-air-surut-berpantulan.jpg", 0, 0.28),
        ("senja/146-pasangan-berjalan-di-tepi-pantai-1756.jpg", 0, 0.28)]
for rel, rot, tg in FOTO:
    im = ImageOps.exif_transpose(Image.open(P / rel)).convert("RGB")
    if rot: im = im.rotate(rot, expand=True)
    im.thumbnail((3200, 3200), Image.LANCZOS)
    g = grade_sunari(im, target=tg) if tg else grade_sunari(im)
    d = T / rel.replace("/", "__"); g.save(d, quality=97, subsampling=0, optimize=True); print("OK", d.name, g.size)
