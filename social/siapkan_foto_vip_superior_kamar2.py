"""Siapkan foto kamar VIP Superior Bungalow (unggahan 7 Des 2026, ketiga): fasilitas, pandangan ke taman & laut, meja rias."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from siapkan_foto_vip_superior_kamar import proses

FOTO = [
    ("22-sudut-fasilitas-kamar", "c5d81dec", (0.5, 0.5), "c5d81dec", (0.55, 0.5)),
    ("23-tempat-tidur-menghadap-taman", "74cbc22e", (0.55, 0.5), "938175d8", (0.5, 0.5)),
    ("24-pintu-kamar-menghadap-laut", "fcc0319f", (0.5, 0.5), "e1db53f2", (0.5, 0.5)),
    ("25-meja-rias-dan-gantungan-baju", "d044213c", (0.5, 0.5), "e351fbae", (0.5, 0.5)),
]
proses(FOTO, Path(sys.argv[1]))
