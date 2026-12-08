"""Ide 2 "Mandi di Bawah Langit": foto kamar mandi VIP Superior Bungalow dengan grade SunaRi (foto saja, untuk dicek).
Master 2400 px + crop feed 4:5 (1620x2025) & story 9:16 (1440x2560) -> assets/photos/sunari-tone/
Pratinjau 1080 px JPG q100 sRGB -> social/upload/mandi-di-bawah-langit/foto-cek/{feed,story}/
Run: python3 social/siapkan_foto_mandi_di_bawah_langit.py <folder_unggahan>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image, ImageCms, ImageFilter, ImageOps
from sunari_grade import grade_sunari
from siapkan_foto_vip_superior_kamar import load, crop, save, ROOT
OUT = ROOT / "sunari-tone"
CEK = Path(__file__).parent / "upload/mandi-di-bawah-langit/foto-cek"
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
# urutan carousel, nama, file feed, (cx,cy), file story, (cx,cy)
FOTO = [
    ("1", "26-bathtub-atap-kaca-dan-palem", "7e9e4bca", (0.5, 0.5), "19ab10fd", (0.5, 0.5)),
    ("2", "28-wastafel-kayu-dan-cermin", "1055a729", (0.5, 0.5), "1055a729", (0.42, 0.5)),
    ("3", "27-wastafel-menghadap-kamar-dan-laut", "2e8c9532", (0.5, 0.5), "2e8c9532", (0.33, 0.5)),
    ("4", "26c-atap-kaca-dan-daun-kelapa", "7e9e4bca", (1100, 500, 2700, 2500), "7e9e4bca", (1300, 0, 2425, 2000)),  # detail resolusi penuh
    ("opsi", "29-toilet-semi-outdoor", "4bd958dd", (0.5, 0.5), "982ff6d9", (0.5, 0.5)),
]
def cek(im, size, p):
    p.parent.mkdir(parents=True, exist_ok=True)
    im.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 45, 2)).save(p, "JPEG", quality=100, subsampling=0, icc_profile=SRGB)
    print("OK", p.relative_to(CEK.parent.parent.parent), size)
if __name__ == "__main__":
    UP = Path(sys.argv[1])
    for no, nama, f, fc, fs, sc in FOTO:
        if len(fc) == 4:  # crop detail dari resolusi asli (kotak piksel)
            g = grade_sunari(ImageOps.exif_transpose(Image.open(UP / f"{f}-image.jpg")).convert("RGB"))
            fd = g.crop(fc).resize((1620, 2025), Image.LANCZOS); save(fd, OUT / f"vip-superior-bungalow__{nama}-feed.jpg")
            st = g.crop(sc).resize((1440, 2560), Image.LANCZOS); save(st, OUT / f"vip-superior-bungalow__{nama}-story.jpg")
            cek(fd, (1080, 1350), CEK / "feed" / f"mandi-{no}-{nama[:2]}.jpg"); cek(st, (1080, 1920), CEK / "story" / f"mandi-{no}-{nama[:2]}.jpg")
            continue
        g = grade_sunari(load(UP, f))
        m = g.copy(); m.thumbnail((2400, 2400), Image.LANCZOS)
        if not (OUT / f"vip-superior-bungalow__{nama}.jpg").exists(): save(m, OUT / f"vip-superior-bungalow__{nama}.jpg")
        fd = crop(g, 4 / 5, *fc).resize((1620, 2025), Image.LANCZOS); save(fd, OUT / f"vip-superior-bungalow__{nama}-feed.jpg")
        st = crop(g if fs == f else grade_sunari(load(UP, fs)), 9 / 16, *sc).resize((1440, 2560), Image.LANCZOS)
        save(st, OUT / f"vip-superior-bungalow__{nama}-story.jpg")
        cek(fd, (1080, 1350), CEK / "feed" / f"mandi-{no}-{nama[:2]}.jpg"); cek(st, (1080, 1920), CEK / "story" / f"mandi-{no}-{nama[:2]}.jpg")
