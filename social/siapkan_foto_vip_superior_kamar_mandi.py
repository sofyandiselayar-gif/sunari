"""Siapkan foto kamar mandi semi-outdoor VIP Superior Bungalow (unggahan 7 Des 2026, keempat)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from siapkan_foto_vip_superior_kamar import proses

FOTO = [
    ("26-bathtub-atap-kaca-dan-palem", "7e9e4bca", (0.5, 0.5), "19ab10fd", (0.5, 0.5)),
    ("27-wastafel-menghadap-kamar-dan-laut", "2e8c9532", (0.5, 0.5), "2e8c9532", (0.33, 0.5)),
    ("28-wastafel-kayu-dan-cermin", "1055a729", (0.5, 0.5), "1055a729", (0.42, 0.5)),
    ("29-toilet-semi-outdoor", "4bd958dd", (0.5, 0.5), "982ff6d9", (0.5, 0.5)),
]
proses(FOTO, Path(sys.argv[1]))
