"""Foto siap unggah Instagram: tajam, Full HD 1080 px, tidak pecah saat diunggah.

Setiap foto menghasilkan tiga versi:
  feed/   1080x1350 (4:5)  - ukuran feed terbesar di Instagram, dipotong dari tengah (atau --fokus)
  asli/   lebar 1080, rasio asli (tanpa potong) selama masih dalam batas Instagram 4:5 s.d. 1.91:1
  story/  1080x1920 (9:16) - foto tegak dipotong; foto mendatar dipasang utuh di atas latar buram dari foto yang sama

Kenapa tidak pecah:
  - Lebar tepat 1080 px = resolusi maksimum Instagram, jadi Instagram tidak memperkecil ulang (itu penyebab utama "pecah").
  - Warna Display P3 (HP Samsung/iPhone) dikonversi ke sRGB dan profil sRGB disematkan (warna tidak pudar).
  - Diperkecil SATU kali dengan Lanczos dari resolusi penuh, lalu ditajamkan di ukuran akhir.
  - JPEG kualitas 95, chroma 4:4:4 (tepi jingga/merah senja tidak bergerigi).

Contoh:
  python scripts/siap_ig.py mentah/2026-12-senja-minggu-lalu output/2026-12-14-foto-siap-ig
  python scripts/siap_ig.py foto.jpg output/x --tajam 1.0 --jernih 0.4 --fokus 0.5,0.7
  --lewati daftar.txt : nama file (satu per baris) yang tidak diproses, mis. foto tanpa izin wajah/anak.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

from warna import buka_srgb, jernihkan, perkecil, pertajam, simpan

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

EKSTENSI = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}
LEBAR = 1080
RASIO_MIN, RASIO_MAKS = 4 / 5, 1.91  # batas rasio feed Instagram (lebar/tinggi)


def akhir(img, tajam):
    return pertajam(img, tajam)


def versi_asli(img, fokus):
    w, h = img.size
    r = min(max(w / h, RASIO_MIN), RASIO_MAKS)
    return perkecil(img, (LEBAR, round(LEBAR / r)), fokus)


def versi_story(img, fokus):
    w, h = img.size
    if w / h <= 0.75:  # foto tegak: potong 9:16
        return perkecil(img, (1080, 1920), fokus)
    # foto mendatar: utuh di tengah, latar = foto yang sama diburamkan & digelapkan (isi foto tidak diubah)
    latar = perkecil(img, (270, 480), fokus).filter(ImageFilter.GaussianBlur(18)).resize((1080, 1920), Image.LANCZOS)
    latar = ImageEnhance.Brightness(latar).enhance(0.55)
    depan = img.resize((1080, round(1080 * h / w)), Image.LANCZOS)
    latar.paste(depan, (0, (1920 - depan.height) // 2))
    return latar


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("masukan", help="file foto atau folder")
    ap.add_argument("keluar", help="folder hasil")
    ap.add_argument("--tajam", type=float, default=0.8, help="penajaman di ukuran akhir, 0-2 (default 0.8)")
    ap.add_argument("--jernih", type=float, default=0.3, help="kontras lokal di resolusi penuh, 0-1 (default 0.3)")
    ap.add_argument("--fokus", default="0.5,0.5", help="titik fokus potong x,y (0-1)")
    ap.add_argument("--lewati", help="file daftar nama foto yang dilewati")
    ap.add_argument("--format", default="feed,asli,story", help="pilih dari feed,asli,story")
    a = ap.parse_args()

    src = Path(a.masukan)
    files = [src] if src.is_file() else sorted(p for p in src.iterdir() if p.suffix.lower() in EKSTENSI)
    lewati = set()
    if a.lewati:
        lewati = {b.strip() for b in Path(a.lewati).read_text().splitlines() if b.strip() and not b.startswith("#")}
    fokus = tuple(float(v) for v in a.fokus.split(","))
    fmt = [f.strip() for f in a.format.split(",")]
    out = Path(a.keluar)
    for f in fmt:
        (out / f).mkdir(parents=True, exist_ok=True)

    n = 0
    for p in files:
        if p.name in lewati or p.stem in lewati:
            print("lewati", p.name)
            continue
        img = jernihkan(buka_srgb(p), a.jernih)
        nama = p.stem + ".jpg"
        if "feed" in fmt:
            simpan(akhir(perkecil(img, (1080, 1350), fokus), a.tajam), out / "feed" / nama, 95)
        if "asli" in fmt:
            simpan(akhir(versi_asli(img, fokus), a.tajam), out / "asli" / nama, 95)
        if "story" in fmt:
            simpan(akhir(versi_story(img, fokus), a.tajam), out / "story" / nama, 95)
        n += 1
        print("ok", nama)
    print(f"{n} foto -> {out}")


if __name__ == "__main__":
    main()
