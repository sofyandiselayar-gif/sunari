"""Persiapan 16 foto senja tambahan 3 Des 2026, 18.09-18.15 WITA (senja/103-118). Tidak membuat desain.
Sama dengan prep_foto_3des.py: luruskan horizon, color grading SunaRi (lebih ringan karena langit sudah jingga pekat),
crop 4:5 & 9:16. Foto asli tidak diubah. Run: python3 social/prep_foto_3des_b.py [folder_unggahan]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from prep_foto_3des import run

# file: (derajat putar, kekuatan grading, pusat-x 4:5, pusat-x 9:16, batas bawah y atau None)
JOBS = {
    "senja/103-afterglow-daun-langit-jingga.jpg": (1.0,  .30, .55, .55, None),
    "senja/104-pelampung-siluet-senja.jpg":       (1.6,  .30, .45, .43, None),
    "senja/105-meja-bundar-afterglow-laut.jpg":   (0,    .35, .50, .55, None),
    "senja/106-kursi-santai-langit-jingga.jpg":   (-1.85,.30, .50, .60, None),
    "senja/107-pandan-laut-bingkai-senja.jpg":    (0,    .40, .45, .45, None),
    "senja/108-ketapang-pandan-dua-tamu.jpg":     (0,    .45, .45, .50, None),  # crop tanpa dua tamu di kanan
    "senja/109-kayak-berjajar-langit-jingga.jpg": (0,    .35, .60, .70, None),
    "senja/110-langit-merah-tepi-pantai.jpg":     (-0.7, .30, .55, .55, None),
    "senja/111-gazebo-pagar-pandan-senja.jpg":    (0,    .30, .50, .45, None),
    "senja/112-gazebo-pandan-laut-jingga.jpg":    (0,    .30, .45, .50, None),
    "senja/113-teras-meja-asbak-senja.jpg":       (0,    .30, .55, .55, .74),   # potong bawah: buang asbak
    "senja/114-teras-a-frame-meja-laut.jpg":      (0,    .30, .62, .65, None),
    "senja/115-teras-gelap-pagar-senja.jpg":      (0,    .30, .62, .62, None),
    "senja/116-teras-pagar-kelapa-senja.jpg":     (0,    .30, .55, .55, None),
    "senja/117-teras-meja-langit-merah.jpg":      (0,    .30, .55, .55, None),
    "senja/118-teras-asbak-kelapa-merah.jpg":     (0,    .30, .55, .55, .85),   # potong bawah: buang asbak
}
SRC = {"103": "e95c67c6", "104": "619f56cc", "105": "429528eb", "106": "2e4478bb", "107": "dc6c9823", "108": "2fd06752",
       "109": "7159808a", "110": "04d79c0a", "111": "c1b48c0f", "112": "0c518996", "113": "70162976", "114": "af5cee56",
       "115": "31759a57", "116": "a68976b7", "117": "b737d75a", "118": "0347ce61"}

if __name__ == "__main__":
    run(JOBS, SRC, pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None)
