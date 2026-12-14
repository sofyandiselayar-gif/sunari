"""Konten "Hujan Siang, Senja Lebih Berwarna": grade SunaRi untuk 7 foto -> assets/photos/sunari-tone/<folder>__<nama>.jpg
Foto senja: grade_sunari(target=0.28) supaya siluet tetap pekat; foto siang: grade_sunari bawaan.
senja/75 punya EXIF orientasi 6: cukup exif_transpose, tanpa putaran tambahan.
Run: python3 social/siapkan_foto_hujan_senja_v2.py"""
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
# Tambahan 14 Des 2026 (unggahan baru): semua foto senja/siluet -> target 0.28
FOTO += [(f"senja/{n}.jpg", 0, 0.28) for n in (
    "160-afterglow-merah-muda-dan-pohon-kelapa", "161-matahari-tenggelam-di-balik-ketapang",
    "162-pelampung-dan-matahari-di-cakrawala", "163-tamu-bersantai-menatap-matahari-terbenam",
    "164-kapal-di-cakrawala-awan-pecah", "165-lampu-taman-setelah-senja", "166-dua-kayak-saat-afterglow",
    "167-kayak-di-pasir-gelap-saat-senja", "168-mendayung-di-laut-keemasan", "169-kayak-di-bawah-ketapang-senja",
    "170-kayak-di-bawah-ketapang-vertikal-a", "171-kayak-di-bawah-ketapang-vertikal-b",
    "172-kayak-di-bawah-ketapang-vertikal-c", "173-awan-hujan-jingga-sisa-sore", "174-awan-hujan-jingga-dan-daun-kelapa")]
FOTO += [(f"senja/{n}.jpg", 0, 0.28) for n in (# tambahan kedua 14 Des 2026
    "175-matahari-terbenam-di-bawah-daun-ketapang", "176-tiga-tamu-menatap-matahari-terbenam", "177-tamu-berfoto-dekat-pelampung-senja", "178-pelampung-dan-tamu-saat-matahari-terbenam", "179-tiga-tamu-di-tepi-pantai-senja-b", "180-tamu-berjalan-di-tepi-laut-senja", "181-matahari-terbenam-di-balik-daun-kelapa", "182-tamu-dan-kayak-di-pasir-gelap-senja", "183-tiga-kayak-saat-matahari-terbenam", "184-matahari-menyentuh-cakrawala", "185-berdua-menatap-matahari-dari-bale", "186-awan-jingga-di-atas-bungalow", "187-matahari-di-balik-awan-dan-daun", "188-afterglow-dari-teras-bungalow", "189-teras-bungalow-menghadap-afterglow")]
for rel, rot, tg in FOTO:
    im = ImageOps.exif_transpose(Image.open(P / rel)).convert("RGB")
    if rot: im = im.rotate(rot, expand=True)
    im.thumbnail((3200, 3200), Image.LANCZOS)
    g = grade_sunari(im, target=tg) if tg else grade_sunari(im)
    d = T / rel.replace("/", "__"); g.save(d, quality=97, subsampling=0, optimize=True); print("OK", d.name, g.size)
