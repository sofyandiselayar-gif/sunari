"""Crop story 9:16 (1440x2560) dengan grade SunaRi untuk Lima Detik Pertama (story IG + TikTok).
Sumber: file tegak asli unggahan (sama dengan crop story di graded/), lalu grade_sunari.
Run: python3 social/siapkan_story_sunari_tone_ldp.py <folder_unggahan>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image
from sunari_grade import grade_sunari
from siapkan_foto_vip_superior_kamar import load, crop, save, ROOT
OUT = ROOT / "sunari-tone"
# nama, file story, (cx, cy)
FOTO = [
    ("13-tangga-teras-dan-taman-tropis", "74e29db9", (0.52, 0.5)),
    ("18-teras-kursi-dan-kamar-terbuka", "3ed3e562", (0.5, 0.5)),
    ("19-kamar-dari-pintu-geser", "559365f7", (0.5, 0.5)),
    ("21-kamar-a-frame-utuh", "b3a53de0", (0.5, 0.5)),
    ("22-sudut-fasilitas-kamar", "c5d81dec", (0.55, 0.5)),
    ("23-tempat-tidur-menghadap-taman", "938175d8", (0.5, 0.5)),
    ("24-pintu-kamar-menghadap-laut", "e1db53f2", (0.5, 0.5)),
    ("26-bathtub-atap-kaca-dan-palem", "19ab10fd", (0.5, 0.5)),
]
if __name__ == "__main__":
    UP = Path(sys.argv[1])
    for nama, f, c in FOTO:

        g = crop(grade_sunari(load(UP, f)), 9 / 16, *c).resize((1440, 2560), Image.LANCZOS)
        save(g, OUT / f"vip-superior-bungalow__{nama}-story.jpg")
