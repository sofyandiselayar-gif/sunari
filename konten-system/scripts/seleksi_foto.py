"""Seleksi foto otomatis dari satu sesi (ratusan foto).

Menilai: ketajaman (per area, jadi foto bokeh tetap dinilai adil), eksposur,
kekuatan warna; mengelompokkan foto yang hampir sama (burst) dan menyimpan
yang terbaik per kelompok. Hasil:
  <keluar>/hasil.csv          semua foto + skor + alasan ditolak
  <keluar>/terpilih/          salinan N foto terbaik (asli tidak diubah)
  <keluar>/lembar-kontak-*.jpg  thumbnail bernomor untuk ditinjau Claude Code

Contoh:
  python scripts/seleksi_foto.py mentah/sesi-12 output/2026-12-10-seleksi --jumlah 30
  python scripts/seleksi_foto.py mentah/senja output/x --senja   # golden hour / siluet
Catatan: baca JPG/PNG/WEBP/TIFF. File RAW (CR3/NEF/ARW) ekspor dulu ke JPG.
HEIC butuh: pip install pillow-heif
"""
import argparse
import csv
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

EKSTENSI = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic"}
LAPLACE = ImageFilter.Kernel((3, 3), [0, 1, 0, 1, -4, 1, 0, 1, 0], scale=1, offset=128)


def buka(f, sisi=1024):
    img = Image.open(f)
    if img.format == "JPEG":
        img.draft("RGB", (sisi, sisi))  # dekode cepat untuk file kamera besar
    img = ImageOps.exif_transpose(img)
    asli = Image.open(f).size
    if (img.width > img.height) != (asli[0] > asli[1]):
        asli = (asli[1], asli[0])  # foto diputar oleh EXIF
    img = img.convert("RGB")
    img.thumbnail((sisi, sisi))
    return img, asli


def ketajaman(img):
    """Rata-rata 3 petak tertajam dari grid 4x4 (subjek tajam + latar bokeh = tetap tajam)."""
    abu = img.convert("L")
    tepi = abu.filter(LAPLACE)
    # PIL tidak memproses 1 px tepi kernel (tetap bernilai asli) → buang agar tidak
    # mengembungkan skor ketajaman semua foto
    tepi = tepi.crop((2, 2, tepi.width - 2, tepi.height - 2))
    w, h = tepi.size
    nilai = []
    for gx in range(4):
        for gy in range(4):
            kotak = (gx * w // 4, gy * h // 4, (gx + 1) * w // 4, (gy + 1) * h // 4)
            nilai.append(ImageStat.Stat(tepi.crop(kotak)).var[0])
    nilai.sort(reverse=True)
    return sum(nilai[:3]) / 3


def eksposur(img):
    abu = img.convert("L")
    hist = abu.histogram()
    n = sum(hist)
    rata = ImageStat.Stat(abu).mean[0] / 255
    putih = sum(hist[250:]) / n
    hitam = sum(hist[:6]) / n
    skor = 1 - min(1, abs(rata - 0.5) * 2.2) - min(0.5, putih * 4) - min(0.5, hitam * 4)
    return max(0.0, skor), rata, putih, hitam


def warna(img):
    """Colorfulness (Hasler & Süsstrunk) pada versi kecil."""
    kecil = img.copy()
    kecil.thumbnail((200, 200))
    rg, yb = [], []
    px = kecil.tobytes()
    for i in range(0, len(px), 3):
        r, g, b = px[i], px[i + 1], px[i + 2]
        rg.append(r - g)
        yb.append(0.5 * (r + g) - b)

    def ms(v):
        m = sum(v) / len(v)
        return m, (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5

    (mrg, srg), (myb, syb) = ms(rg), ms(yb)
    return ((srg ** 2 + syb ** 2) ** 0.5 + 0.3 * (mrg ** 2 + myb ** 2) ** 0.5)


def dhash(img, n=8):
    kecil = img.convert("L").resize((n + 1, n), Image.LANCZOS)
    px = list(kecil.tobytes())
    bit = 0
    for y in range(n):
        for x in range(n):
            bit = (bit << 1) | (px[y * (n + 1) + x] > px[y * (n + 1) + x + 1])
    return bit


def peringkat(nilai):
    """Ubah ke persentil 0-1 di dalam sesi."""
    urut = sorted(nilai)
    n = len(urut) - 1 or 1
    return [urut.index(v) / n for v in nilai]


def lembar_kontak(daftar, tujuan, kolom=5, sel=300):
    try:
        fnt = ImageFont.load_default(size=18)
    except TypeError:
        fnt = ImageFont.load_default()
    baris = (len(daftar) + kolom - 1) // kolom
    lembar = Image.new("RGB", (kolom * sel, baris * (sel + 30)), "white")
    d = ImageDraw.Draw(lembar)
    for i, r in enumerate(daftar):
        img = Image.open(r["jalur"])
        img.draft("RGB", (sel, sel))
        img = ImageOps.exif_transpose(img).convert("RGB")
        img.thumbnail((sel - 10, sel - 10))
        x, y = (i % kolom) * sel, (i // kolom) * (sel + 30)
        lembar.paste(img, (x + (sel - img.width) // 2, y + (sel - img.height) // 2))
        d.text((x + 6, y + sel + 4), f"#{r['peringkat']} {r['file'][:22]} {r['skor']:.0f}", fill="black", font=fnt)
    lembar.save(tujuan, quality=85)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("masuk")
    ap.add_argument("keluar")
    ap.add_argument("--jumlah", type=int, default=30, help="jumlah foto terpilih")
    ap.add_argument("--mirip", type=int, default=5, help="ambang kemiripan dHash (0-64), makin kecil makin ketat")
    ap.add_argument("--senja", action="store_true", help="longgarkan ambang gelap/highlight untuk foto senja & siluet")
    a = ap.parse_args()

    masuk, keluar = Path(a.masuk), Path(a.keluar)
    if masuk.resolve() == keluar.resolve():
        raise SystemExit("Folder keluar harus berbeda dari folder masuk.")
    files = [f for f in sorted(masuk.rglob("*")) if f.suffix.lower() in EKSTENSI]
    if not files:
        raise SystemExit(f"Tidak ada foto di {masuk}")

    data = []
    for i, f in enumerate(files, 1):
        try:
            img, (w, h) = buka(f)
        except Exception as err:
            print(f"! lewati {f.name}: {err}")
            continue
        e, terang, putih, hitam = eksposur(img)
        data.append(dict(file=f.name, jalur=str(f), lebar=w, tinggi=h,
                         orientasi="vertikal" if h > w else "horizontal" if w > h else "persegi",
                         tajam_mentah=ketajaman(img), eksposur=e, terang=terang,
                         putih=putih, hitam=hitam, warna_mentah=warna(img), hash=dhash(img)))
        if i % 25 == 0:
            print(f"… {i}/{len(files)} dianalisis")

    # ambang absolut (bukan persentil) supaya foto tajam tidak ikut dibuang
    ambang = (dict(tajam=25, putih=0.30, hitam=0.60, terang=0.06) if a.senja
              else dict(tajam=40, putih=0.08, hitam=0.15, terang=0.18))
    tp = peringkat([r["tajam_mentah"] for r in data])
    wp = peringkat([r["warna_mentah"] for r in data])
    for r, t, wr in zip(data, tp, wp):
        r["tajam"] = t
        r["warna"] = wr
        r["skor"] = 100 * (0.45 * t + 0.30 * r["eksposur"] + 0.25 * wr)
        alasan = []
        # persentil hanya dipakai pada sesi besar (>= 20 foto) dan tidak untuk mode senja,
        # karena foto senja memang halus/sedikit tepi
        relatif = len(data) >= 20 and not a.senja and t < 0.10
        if r["tajam_mentah"] < ambang["tajam"] or relatif:
            alasan.append("buram")
        if r["putih"] > ambang["putih"]:
            alasan.append("highlight terbakar")
        if r["hitam"] > ambang["hitam"] or r["terang"] < ambang["terang"]:
            alasan.append("terlalu gelap")
        r["ditolak"] = ", ".join(alasan)

    # kelompok mirip (burst): simpan skor tertinggi per kelompok
    data.sort(key=lambda r: r["skor"], reverse=True)
    wakil = []
    for r in data:
        kembar = next((w for w in wakil if bin(w["hash"] ^ r["hash"]).count("1") <= a.mirip), None)
        if kembar:
            r["ditolak"] = (r["ditolak"] + ", " if r["ditolak"] else "") + f"mirip {kembar['file']}"
        else:
            wakil.append(r)

    lolos = [r for r in data if not r["ditolak"]]
    pilih = lolos[: a.jumlah]
    for i, r in enumerate(pilih, 1):
        r["peringkat"] = i

    (keluar / "terpilih").mkdir(parents=True, exist_ok=True)
    for r in pilih:
        shutil.copy2(r["jalur"], keluar / "terpilih" / f"{r['peringkat']:03d}_{r['file']}")

    with open(keluar / "hasil.csv", "w", newline="", encoding="utf-8") as fcsv:
        kol = ["peringkat", "file", "skor", "tajam", "eksposur", "warna", "orientasi", "lebar", "tinggi", "ditolak"]
        wr = csv.DictWriter(fcsv, fieldnames=kol, extrasaction="ignore")
        wr.writeheader()
        for r in data:
            wr.writerow({**r, "peringkat": r.get("peringkat", ""), "skor": round(r["skor"], 1),
                         "tajam": round(r["tajam"], 2), "eksposur": round(r["eksposur"], 2),
                         "warna": round(r["warna"], 2)})

    for n, awal in enumerate(range(0, len(pilih), 20), 1):
        lembar_kontak(pilih[awal:awal + 20], keluar / f"lembar-kontak-{n}.jpg")

    ditolak = len(data) - len(lolos)
    print(f"Selesai: {len(data)} foto dianalisis, {ditolak} ditolak (buram/eksposur/mirip), "
          f"{len(pilih)} terpilih → {keluar/'terpilih'}")


if __name__ == "__main__":
    main()
