"""Periksa konten sebelum posting terhadap aturan brand SunaRi.

Pakai:  python scripts/lint.py output/<tanggal>-<slug>
Memeriksa konten.json / reels.json / caption.txt di folder itu.
Keluar dengan kode 1 jika ada ERROR (WARNING tidak menggagalkan).
"""
import json
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
KATALOG = AKAR.parent / "assets" / "photos" / "KATALOG_FOTO.md"

HARGA_KAMAR = re.compile(r"(harga|tarif|rate)\s*(per\s*malam\s*)?(kamar|bungalow|villa)|"
                         r"(kamar|bungalow|villa)[^.\n]{0,40}(rp\.?\s*\d|\d+\s*(rb|ribu|k\b|juta))|"
                         r"(mulai\s*dari|start(ing)?\s*from)\s*rp", re.I)
SUPERLATIF = re.compile(r"\b(terbaik|terindah|paling\s+\w+|nomor\s*1|no\.?\s*1|satu-satunya|"
                        r"the best|number one|#1|terbesar|termurah)\b", re.I)
HARD_SELL = re.compile(r"\b(beli sekarang|buruan|jangan sampai ketinggalan|diskon gila|"
                       r"segera pesan|last chance|stok terbatas|booking sekarang juga)\b", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
KATA_MAKS = 12


def kata(s):
    return len(re.findall(r"\S+", s or ""))


def teks_slide(s):
    bagian = []
    for k, v in s.items():
        if k in ("tipe", "foto", "foto_atas", "foto_bawah"):
            continue
        if isinstance(v, str):
            bagian.append((k, v))
        elif isinstance(v, list):
            for item in v:
                bagian.append((k, " ".join(item) if isinstance(item, list) else str(item)))
    return bagian


def status_katalog():
    """Ambil nama file foto bertanda ✂️ / 👤 / ❓ dari katalog (heuristik per baris)."""
    hasil = {}
    if not KATALOG.exists():
        return hasil
    for baris in KATALOG.read_text(encoding="utf-8").splitlines():
        for nama in re.findall(r"`([\w\-/\.]+\.(?:jpg|jpeg|png|webp))`", baris):
            tanda = [t for t in ("✂️", "👤", "❓") if t in baris]
            if tanda:
                hasil[Path(nama).name] = tanda
    return hasil


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    folder = Path(sys.argv[1])
    if not folder.is_dir():
        raise SystemExit(f"Folder tidak ditemukan: {folder}")
    err, warn = [], []
    E = lambda m: err.append(m)
    W = lambda m: warn.append(m)

    teks_semua = []
    konten = folder / "konten.json"
    if konten.exists():
        d = json.loads(konten.read_text(encoding="utf-8"))
        slides = d.get("slides", [])
        fmt = d.get("format", "feed")
        n = len(slides)
        if fmt == "feed" and not 7 <= n <= 10:
            W(f"Carousel feed {n} slide; aturan akun 7–10 slide.")
        if slides and slides[-1].get("tipe") != "cta":
            E("Slide terakhir harus tipe 'cta'.")
        if slides and slides[0].get("tipe") == "cta":
            E("Slide pertama tidak boleh CTA/logo; harus hook.")
        cta = " ".join(v for _, v in teks_slide(slides[-1])) if slides else ""
        if slides and "0821-8903-3044" not in cta and "082189033044" not in cta.replace("-", "").replace(" ", ""):
            W("CTA terakhir belum memuat WhatsApp 0821-8903-3044.")
        fotos, katalog = [], status_katalog()
        for i, s in enumerate(slides, 1):
            for k, v in teks_slide(s):
                teks_semua.append(v)
                if k in ("judul", "teks", "label") and kata(v) > KATA_MAKS:
                    W(f"Slide {i} '{k}': {kata(v)} kata (> {KATA_MAKS}).")
                if HARGA_KAMAR.search(v):
                    E(f"Slide {i}: tampak memuat harga kamar ('{v[:50]}'). Dilarang di media sosial.")
                if s.get("tipe") == "kutipan" and k == "nama":
                    W(f"Slide {i}: kutipan dari '{v}'. Pastikan tercatat di data/izin.md.")
            if s.get("tipe") == "harga":
                for a, _ in s.get("baris", []):
                    if re.search(r"kamar|bungalow|villa|menginap|room", a, re.I):
                        E(f"Slide {i} (harga): baris '{a}' tampak tarif kamar. Hanya biaya trip.")
            for key in ("foto", "foto_atas", "foto_bawah"):
                if s.get(key):
                    fotos.append((i, s[key]))
        vistos = {}
        for i, f in fotos:
            nama = Path(f).name
            if nama in vistos:
                E(f"Foto '{nama}' dipakai berulang (slide {vistos[nama]} dan {i}).")
            vistos[nama] = i
            base = re.sub(r"_(feed|story)$", "", Path(f).stem)
            for kat, tanda in katalog.items():
                if Path(kat).stem == base:
                    if "✂️" in tanda:
                        W(f"Slide {i}: {kat} bertanda ✂️ (cap tanggal); pastikan sudah dipotong.")
                    if "👤" in tanda:
                        E(f"Slide {i}: {kat} bertanda 👤; butuh izin di data/izin.md.")
                    if "❓" in tanda:
                        E(f"Slide {i}: {kat} bertanda ❓ (fasilitas belum dikonfirmasi).")
        if not any(folder.glob("*.png")):
            W("Belum ada PNG hasil render di folder ini.")

    reels = folder / "reels.json"
    if reels.exists():
        d = json.loads(reels.read_text(encoding="utf-8"))
        klip = d.get("klip", [])
        total = sum(float(k.get("durasi", 3)) for k in klip)
        if klip and float(klip[0].get("durasi", 3)) > 3:
            W("Klip pertama (hook) lebih dari 3 detik.")
        if not 7 <= total <= 15:
            W(f"Durasi Reels {total:.0f} detik; saran 7–15 detik.")
        for i, k in enumerate(klip, 1):
            t = k.get("teks", "")
            teks_semua.append(t)
            if kata(t) > 10:
                W(f"Reels klip {i}: teks {kata(t)} kata (> 10).")

    caption = folder / "caption.txt"
    if caption.exists():
        c = caption.read_text(encoding="utf-8")
        teks_semua.append(c)
        if "#sunarisunsetmoment" not in c.lower():
            E("Caption tanpa hashtag wajib #sunarisunsetmoment.")
        if len(EMOJI.findall(c)) > 3:
            W(f"Caption memuat {len(EMOJI.findall(c))} emoji (maks 3).")
        if "0821-8903-3044" not in c:
            W("Caption belum memuat WhatsApp 0821-8903-3044.")
        if not re.search(r"\b(the|where|your|our|sunset|with|and)\b", c, re.I):
            W("Caption tampaknya belum punya baris bahasa Inggris.")
        tags = re.findall(r"#\w+", c)
        if not 10 <= len(tags) <= 16:
            W(f"Hashtag {len(tags)} buah (disarankan 11–16 termasuk wajib).")
    else:
        W("caption.txt belum ada.")

    gabung = "\n".join(teks_semua)
    for m in HARGA_KAMAR.finditer(gabung):
        E(f"Teks memuat indikasi harga kamar: '{m.group(0)[:50]}'.")
    for m in SUPERLATIF.finditer(gabung):
        W(f"Klaim superlatif '{m.group(0)}': pastikan ada bukti di data/fakta.md.")
    for m in HARD_SELL.finditer(gabung):
        E(f"Gaya hard selling: '{m.group(0)}'. Akun memakai soft selling.")
    for m in re.finditer(r"(?<![#\w])(?<!Pantai )(?:Sunari|sunari)\b", gabung):
        W("Tulis brand sebagai 'SunaRi' (bukan 'Sunari'/'sunari'), kecuali dalam hashtag.")
        break

    for m in err:
        print("ERROR  ", m)
    for m in warn:
        print("WARNING", m)
    print(f"\n{len(err)} error, {len(warn)} warning.")
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
