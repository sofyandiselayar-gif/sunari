"""Persiapan 19 foto 'Perbaikan atap bungalow / behind the scene' (unggahan 14 Des 2026).
Asli -> assets/photos/perbaikan-bungalow/<nama>.jpg (q100, tegak), grade -> sunari-tone/perbaikan-bungalow__<nama>.jpg
Run: python3 social/siapkan_foto_perbaikan_bungalow.py <folder_unggahan>"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
sys.path.insert(0, str(Path(__file__).parent))
from sunari_grade import grade_sunari
P = Path(__file__).resolve().parent.parent / "assets/photos"; D = P / "perbaikan-bungalow"; T = P / "sunari-tone"
U = Path(sys.argv[1]) if len(sys.argv) > 1 else None
FOTO = [("faa5b417", "01-bungalow-a-frame-dan-pekerja-di-puncak-atap"), ("1cd416ed", "02-menata-rumbia-di-puncak-atap"),
 ("f7b7e42a", "03-menarik-lembar-rumbia-lama"), ("3388bd50", "04-bungalow-dan-pekerja-di-atap-dari-taman"),
 ("69a9aadb", "05-menurunkan-ember-dengan-tali"), ("2085ecb3", "06-serah-terima-ember-di-atap"),
 ("20e61e93", "07-dua-pekerja-memasang-rumbia"), ("225697cb", "08-mengangkat-lembar-rumbia-baru"),
 ("cea6e2e9", "09-tangga-di-atap-rumbia"), ("81ab0dd1", "10-pekerja-dan-tangga-di-lereng-atap"),
 ("2dcd4f92", "11-naik-tangga-dekat-pohon-palem"), ("f8f1bf2e", "12-memperbaiki-atap-bawah-diawasi"),
 ("6e6f19b4", "13-tambalan-rumbia-baru-dan-tangga"), ("b1bee079", "14-pekerja-di-atap-di-antara-kelapa"),
 ("4f79871c", "15-menambal-atap-dari-tangga"), ("56c5a0a0", "16-menatap-atap-dari-tangga"),
 ("789903ed", "17-deretan-bungalow-di-balik-pohon-kelapa"), ("dc2b9b0a", "18-restoran-dilihat-dari-bar"),
 ("aedec70c", "19-pekerja-di-atap-di-balik-tanaman")]
for key, nama in FOTO:
    src = D / f"{nama}.jpg"
    if U:
        im = ImageOps.exif_transpose(Image.open(next(U.glob(f"{key}-*")))).convert("RGB")
        im.save(src, quality=100, subsampling=0)
    im = Image.open(src).convert("RGB"); im.thumbnail((3200, 3200), Image.LANCZOS)
    g = grade_sunari(im); d = T / f"perbaikan-bungalow__{nama}.jpg"
    g.save(d, quality=97, subsampling=0, optimize=True); print("OK", d.name, g.size)
