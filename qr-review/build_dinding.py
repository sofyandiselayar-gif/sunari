"""Poster dinding A4 (bisa diperbesar ke A3). Jalankan setelah build_senja.py:
python3 qr-review/build_dinding.py && node qr-review/render.js dinding"""
from build import DIR

src = (DIR / "senja.html").read_text(encoding="utf-8")
# margin putih 5 mm agar tidak terpotong printer biasa
src = src.replace("size:105mm 148mm", "size:210mm 297mm").replace(
    "width:105mm;height:148mm", "width:200mm;height:282.8mm;padding:7.1mm 5mm")
(DIR / "dinding.html").write_text(src, encoding="utf-8")
