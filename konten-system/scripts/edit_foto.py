"""Edit foto massal: konversi warna ke sRGB, koreksi warna per preset, crop ke feed/story, pasang logo.

Contoh:
  python scripts/edit_foto.py mentah/sesi-1 output/2026-12-10-edit --preset pantai --format semua --logo brand/logo.png

Kualitas tertinggi untuk Instagram (dipakai mulai seri Ramah Anak):
  python scripts/edit_foto.py <folder> <keluar> --format feed --maks --jernih 0.5
  --maks   : simpan potongan resolusi PENUH (tanpa diperkecil). render.py --ig memperkecilnya SATU kali
             (Lanczos) ke 1080 px lalu menajamkan di ukuran akhir ("tajam_akhir" di konten.json).
  --jernih : kontras lokal (clarity) untuk foto mendung/berkabut, 0-1 (0.5 = halus).
Profil warna foto (mis. Display P3 dari HP) selalu dikonversi ke sRGB; hasil memuat profil sRGB.
Masukan boleh satu file atau satu folder.
"""
import argparse
from pathlib import Path

from PIL import ImageFilter, Image, ImageEnhance, ImageOps

from warna import icc_dari, jernihkan, ke_srgb, potong_rasio, simpan

FORMAT = {"feed": (1080, 1350), "story": (1080, 1920)}

# kecerahan, kontras, saturasi, kehangatan (+ = hangat), angkat shadow (0-1)
PRESET = {
    "natural":  dict(cerah=1.03, kontras=1.05, saturasi=1.05, hangat=0.02, shadow=0.10),
    "pantai":   dict(cerah=1.04, kontras=1.08, saturasi=1.15, hangat=0.03, shadow=0.15),
    "interior": dict(cerah=1.10, kontras=1.03, saturasi=1.02, hangat=0.01, shadow=0.30),
    "sunset":   dict(cerah=1.00, kontras=1.08, saturasi=1.08, hangat=0.03, shadow=0.10),  # hangat dijaga rendah: kulit tidak oranye
}
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

EKSTENSI = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}


def skala(nilai, kekuatan):
    """Kurangi efek preset ke arah netral (1.0) sesuai kekuatan."""
    return 1 + (nilai - 1) * kekuatan


def angkat_shadow(img, jumlah):
    if jumlah <= 0:
        return img
    lut = [min(255, int(i + jumlah * (255 - i) * (1 - i / 255) ** 2)) for i in range(256)]
    return img.point(lut * 3)


def kehangatan(img, jumlah):
    if jumlah == 0:
        return img
    r, g, b = img.split()
    r = r.point(lambda v: min(255, int(v * (1 + jumlah))))
    b = b.point(lambda v: min(255, int(v * (1 - jumlah))))
    return Image.merge("RGB", (r, g, b))


def koreksi(img, p, kekuatan):
    img = angkat_shadow(img, p["shadow"] * kekuatan)
    img = ImageEnhance.Brightness(img).enhance(skala(p["cerah"], kekuatan))
    img = ImageEnhance.Contrast(img).enhance(skala(p["kontras"], kekuatan))
    img = ImageEnhance.Color(img).enhance(skala(p["saturasi"], kekuatan))
    img = kehangatan(img, p["hangat"] * kekuatan)
    return ImageEnhance.Sharpness(img).enhance(1 + 0.2 * kekuatan)


def pasang_logo(img, logo, lebar_rel=0.12, margin_rel=0.04, opasitas=0.85):
    w, h = img.size
    lw = int(w * lebar_rel)
    lh = int(logo.height * lw / logo.width)
    lg = logo.resize((lw, lh), Image.LANCZOS)
    if opasitas < 1:
        alpha = lg.getchannel("A").point(lambda a: int(a * opasitas))
        lg.putalpha(alpha)
    m = int(w * margin_rel)
    hasil = img.convert("RGBA")
    hasil.alpha_composite(lg, (w - lw - m, h - lh - m))
    return hasil.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("masuk")
    ap.add_argument("keluar")
    ap.add_argument("--preset", choices=PRESET, default="natural")
    ap.add_argument("--format", choices=["feed", "story", "semua", "asli"], default="semua")
    ap.add_argument("--logo", help="mis. ../assets/logo-sunari-color-dark.png (hanya foto lepasan)")
    ap.add_argument("--fokus", default="0.5,0.5", help="titik fokus crop x,y (0-1), default tengah")
    ap.add_argument("--kekuatan", type=float, default=1.0, help="0-1.5, default 1.0")
    ap.add_argument("--hd", action="store_true", help="simpan 2x (2160 lebar) agar render --ig tetap tajam")
    ap.add_argument("--tajam", type=float, default=0, help="unsharp mask setelah resize, 0-2 (mis. 1.0)")
    ap.add_argument("--maks", action="store_true",
                    help="simpan potongan resolusi penuh; render.py --ig yang memperkecil + menajamkan (terbaik)")
    ap.add_argument("--jernih", type=float, default=0, help="kontras lokal/clarity 0-1 (mis. 0.5)")
    ap.add_argument("--crop", help="potong dulu x0,y0,x1,y1 (piksel, setelah orientasi EXIF dibenahi)")
    ap.add_argument("--icc-cadangan", help="profil warna untuk foto TANPA profil (file .icc atau foto asli dari HP yang sama)")
    ap.add_argument("--nama", help="nama file hasil (tanpa _feed/_story); hanya untuk masukan satu file")
    a = ap.parse_args()

    masuk, keluar = Path(a.masuk), Path(a.keluar)
    if masuk.resolve() == keluar.resolve():
        raise SystemExit("Folder keluar harus berbeda dari folder masuk (foto asli tidak boleh ditimpa).")
    keluar.mkdir(parents=True, exist_ok=True)
    logo = Image.open(a.logo).convert("RGBA") if a.logo else None
    fx, fy = (float(v) for v in a.fokus.split(","))
    formats = ["feed", "story"] if a.format == "semua" else [a.format]

    if masuk.is_file():
        files = [masuk]
    else:
        files = [f for f in sorted(masuk.iterdir()) if f.suffix.lower() in EKSTENSI]
    if not files:
        raise SystemExit(f"Tidak ada foto di {masuk}")
    if a.nama and len(files) != 1:
        raise SystemExit("--nama hanya untuk masukan satu file")
    cadangan = icc_dari(a.icc_cadangan) if a.icc_cadangan else None
    for f in files:
        # catatan: foto ✂️ (cap tanggal) di KATALOG_FOTO.md harus dipotong lewat --fokus/crop manual
        asli = Image.open(f)
        icc = asli.info.get("icc_profile") or cadangan
        img = ImageOps.exif_transpose(asli).convert("RGB")
        if a.crop:
            img = img.crop(tuple(int(v) for v in a.crop.split(",")))
        img = ke_srgb(img, icc)  # Display P3 (HP) -> sRGB: warna sama dengan yang terlihat di galeri HP
        img = koreksi(img, PRESET[a.preset], a.kekuatan)
        img = jernihkan(img, a.jernih)
        for fmt in formats:
            if fmt == "asli":
                out = img
            elif a.maks:  # resolusi penuh, potongan berkoordinat bulat (tanpa resampling)
                w, h = FORMAT[fmt]
                out = potong_rasio(img, w / h, (fx, fy))
            else:
                ukuran = tuple(v * (2 if a.hd else 1) for v in FORMAT[fmt])
                out = ImageOps.fit(img, ukuran, Image.LANCZOS, centering=(fx, fy))
                if a.tajam > 0:  # pertajam di ukuran akhir: detail tidak hilang saat diperkecil
                    out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=int(90 * a.tajam), threshold=2))
            if logo:
                out = pasang_logo(out, logo)
            tujuan = keluar / f"{a.nama or f.stem}_{fmt}.jpg"
            simpan(out, tujuan, kualitas=97 if a.maks else 95)
            print("✓", tujuan, f"{out.size[0]}x{out.size[1]}")
    print(f"Selesai: {len(files)} foto x {len(formats)} format")


if __name__ == "__main__":
    main()
