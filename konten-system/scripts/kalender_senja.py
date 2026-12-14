"""Buat konten.json carousel "Kalender Senja" Januari–Desember (jam matahari terbenam, WITA).

Jam dihitung astronomis untuk Pantai Sunari (rumus & koordinat sama dengan
../social/build_kalender_harian.py: 6.13°LS, 120.47°BT), dibulatkan ke menit.
Sudah dicocokkan dengan foto ber-jam resort (Jun–Sep, Nov): selisih beberapa menit.

Pakai:
  python scripts/kalender_senja.py <keluar> --tahun 2027 --foto <15 foto berurutan>
  urutan foto: sampul, Jan, Feb, ..., Des, latar kalender, CTA
Story 1080x1920: tambah --format story (foto hasil edit_foto --format story).
Lalu: python scripts/render.py <keluar>/konten.json --ig
"""
import argparse
import calendar
import datetime as dt
import json
import math
from pathlib import Path

LAT, LON = -6.13, 120.47
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus",
         "September", "Oktober", "November", "Desember"]
PENDEK = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def terbenam(d):
    """Menit sejak tengah malam WITA (UTC+8)."""
    g = 2 * math.pi / 365 * (d.timetuple().tm_yday - 1)
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
           + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(LAT)) * math.cos(dec))
                                - math.tan(math.radians(LAT)) * math.tan(dec)))
    return round(720 - 4 * (LON - ha) - eot + 480)


def jam(m):
    return f"{m // 60:02d}.{m % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("keluar")
    ap.add_argument("--tahun", type=int, default=dt.date.today().year + 1)
    ap.add_argument("--foto", nargs=15, required=True)
    ap.add_argument("--format", choices=["feed", "story"], default="feed")
    a = ap.parse_args()
    f = a.foto
    slides = [{"tipe": "foto", "foto": f[0], "label": "Kalender senja",
               "judul": "Jam berapa senja di Selayar, tiap bulan?",
               "teks": "Ketuk sampai bulan liburanmu" if a.format == "story" else "Geser sampai bulan liburanmu"}]
    kal = []
    for i in range(12):
        n = calendar.monthrange(a.tahun, i + 1)[1]
        v = [terbenam(dt.date(a.tahun, i + 1, d)) for d in range(1, n + 1)]
        tengah = v[14]
        slides.append({"tipe": "jam", "foto": f[i + 1], "bulan": BULAN[i], "jam": jam(tengah),
                       "keterangan": f"WITA · matahari terbenam, pertengahan {BULAN[i]}",
                       "info": [[f"1 {PENDEK[i]}", jam(v[0])], [f"{n} {PENDEK[i]}", jam(v[-1])],
                                ["Golden hour", "±" + jam(tengah - 60)]],
                       "nomor": f"{i + 1:02d} / 12"})
        kal.append([PENDEK[i], jam(tengah), f"{jam(min(v))}–{jam(max(v))}"])
        print(f"{BULAN[i]:<10} 1: {jam(v[0])}  15: {jam(tengah)}  {n}: {jam(v[-1])}")
    slides.append({"tipe": "kalender", "foto": f[13], "judul": "Jam senja 12 bulan", "bulan": kal,
                   "catatan": "WITA, pertengahan bulan (rentang sebulan di bawahnya). Dihitung astronomis "
                              "untuk Pantai Sunari; bisa bergeser beberapa menit, dan awan bisa menutup matahari.",
                   "kaki_kanan": "Screenshot ✦" if a.format == "story" else "Simpan ✦"})
    slides.append({"tipe": "cta", "foto": f[14], "judul": "Simpan untuk liburanmu",
                   "teks": "Tag orang yang mau kamu ajak", "tombol": "WhatsApp 0821-8903-3044"})
    keluar = Path(a.keluar)
    keluar.mkdir(parents=True, exist_ok=True)
    data = {"format": a.format, "logo": "../assets/logo-sunari-color-dark.png", "slides": slides}
    (keluar / "konten.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("✓", keluar / "konten.json")


if __name__ == "__main__":
    main()
