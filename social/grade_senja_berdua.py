"""Color grading carousel "Senja Berdua" -> assets/photos/graded/berdua__*.jpg (foto asli tidak diubah).
Look SunaRi (fungsi dari grade_satu_hari.py), kecerahan rata-rata disamakan antar slide.
Run: python3 social/grade_senja_berdua.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import grade_satu_hari as g
from PIL import Image
JOBS = [("60-berdua-bawah-payung-kelapa-1753.jpg", .35, None), ("29-dua-kursi-menghadap-senja.jpg", .35, .36),
        ("50-meja-dua-gelas-bawah-daun-1752.jpg", .35, .34), ("64-kayak-double-bawah-matahari-1750.jpg", .35, .38),
        ("75-afterglow-dua-sahabat.jpg", .4, .38), ("34-pasangan-selfie-bawah-daun.jpg", .35, .32),
        ("54-payung-lampu-matahari-1751.jpg", .35, .36), ("42-teras-bingkai-daun-1744.jpg", .3, .26),
        ("53-afterglow-lampu-gantung-1807.jpg", .35, .36)]
if __name__ == "__main__":
    for f, s, t in JOBS:
        name, size = g.grade("senja/" + f, s, t)
        p = g.R / "graded" / name; p.rename(p.with_name("berdua__" + f)); print("berdua__" + f, size)
