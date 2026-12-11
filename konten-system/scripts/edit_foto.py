"""Edit foto massal: koreksi warna per preset, crop ke feed/story, pasang logo.

Contoh:
  python scripts/edit_foto.py mentah/sesi-1 output/2026-12-10-edit --preset pantai --format semua --logo brand/logo.png
"""
import argparse
from pathlib import Path

from PIL import ImageFilter, Image, ImageEnhance, ImageOps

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
    a = ap.parse_args()

    masuk, keluar = Path(a.masuk), Path(a.keluar)
    if masuk.resolve() == keluar.resolve():
        raise SystemExit("Folder keluar harus berbeda dari folder masuk (foto asli tidak boleh ditimpa).")
    keluar.mkdir(parents=True, exist_ok=True)
    logo = Image.open(a.logo).convert("RGBA") if a.logo else None
    fx, fy = (float(v) for v in a.fokus.split(","))
    formats = ["feed", "story"] if a.format == "semua" else [a.format]

    files = [f for f in sorted(masuk.iterdir()) if f.suffix.lower() in EKSTENSI]
    if not files:
        raise SystemExit(f"Tidak ada foto di {masuk}")
    for f in files:
        # catatan: foto ✂️ (cap tanggal) di KATALOG_FOTO.md harus dipotong lewat --fokus/crop manual
        img = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        img = koreksi(img, PRESET[a.preset], a.kekuatan)
        for fmt in formats:
            ukuran = tuple(v * (2 if a.hd else 1) for v in FORMAT.get(fmt, (0, 0)))
            out = img if fmt == "asli" else ImageOps.fit(img, ukuran, Image.LANCZOS, centering=(fx, fy))
            if a.tajam > 0:  # pertajam di ukuran akhir: detail tidak hilang saat diperkecil
                out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=int(90 * a.tajam), threshold=2))
            if logo:
                out = pasang_logo(out, logo)
            tujuan = keluar / f"{f.stem}_{fmt}.jpg"
            out.save(tujuan, "JPEG", quality=95, subsampling=0, optimize=True, progressive=True)
            print("✓", tujuan)
    print(f"Selesai: {len(files)} foto x {len(formats)} format")


if __name__ == "__main__":
    main()
