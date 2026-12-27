"""Kolase "tumpukan foto cetak" senja Pantai Sunari tahun 2026.

6 story (1080x1920) + 8 slide feed (1080x1350), foto asli, tidak berulang dalam satu seri.
Pakai: python3 social/build_senja_2026.py && node social/render_senja_2026.js
"""
import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "social/senja-2026/.tmp"
TMP.mkdir(parents=True, exist_ok=True)

# Titik fokus vertikal (0 atas, 1 bawah). Tidak dipakai: 02b (kembar), 58/80/82/83/84 (wajah),
# 69 (botol minuman), 79 (barang pribadi). Foto ber-cap tanggal dipotong di bagian capnya.
LEBAR = {"59": .5, "70": .6, "73": .65, "81": .45, "71": .5, "33": .7, "a01": .7, "35": .5, "57": .5, "30": .75,
         "28": .5, "19": .6, "15": .42, "16": .58, "17": .55, "18": .55, "20": .72, "37": .62, "56": .72,
         "54": .62, "44": .6, "66": .92, "39": .55, "40": .62, "11": .6}
KOTAK = {"76": .5, "77": .5, "72": .5, "09": .5, "10": .5, "74": .55, "75": .6, "78": .5, "32": .5, "05": .65,
         "12": .5, "61": .5}
TEGAK = {"01": .5, "02": .45, "26": .45, "21": .6, "49": .7, "03": .5, "48": .6, "51": .45, "62": .6, "63": .6,
         "64": .75, "65": .6, "67": .8, "68": .5, "60": .7, "47": .6, "34": .55, "31": .5, "50": .55,
         "a03": .6, "a06": .5, "a07": .6, "a08": .6}
BUANG = {"02b", "58", "69", "79", "80", "82", "83", "84"}
RASIO = {"P": .75, "L": 4 / 3, "S": 1.0}


def sumber():
    s = {p.name.split("-")[0]: p for p in sorted((ROOT / "assets/photos/senja").glob("*.jpg"))}
    for p in (ROOT / "assets/photos/aktivitas").glob("*.jpg"):
        if p.name[:2] in ("01", "03", "05", "06", "07", "08"):
            s["a" + p.name[:2]] = p
    return {k: v for k, v in s.items() if k not in BUANG}


SRC = sumber()


def potong(job):
    k, t, f = job
    out = TMP / f"{k}-{t}.jpg"
    im = Image.open(SRC[k])
    im.draft("RGB", (1600, 1600))
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size
    r = RASIO[t]
    if w / h > r:
        cw, ch = h * r, h
    else:
        cw, ch = w, w / r
    x = (w - cw) / 2
    y = min(max(f * h - ch / 2, 0), h - ch)
    lebar = 1500 if t == "L" else 1000
    im.resize((lebar, round(lebar / r)), Image.LANCZOS, box=(x, y, x + cw, y + ch)).save(out, quality=92)


# Susunan baris: huruf = satu foto, tuple = dua foto ditumpuk.
STORY = [["P", ("L", "L"), "P"], ["L", "P"], ["P", ("S", "L"), "P"], ["P", "S", "P"]]
FEED = [["P", ("L", "S"), "P"], ["P", "L"], ["P", "P", "P"]]


def bagi(susunan, papan):
    """Isi slot tiap papan bergiliran agar foto yang mirip (nomor berurutan) terpisah papan."""
    slot = [t for b in susunan for c in b for t in (c if isinstance(c, tuple) else (c,))]
    kolam = {"L": list(LEBAR), "S": list(KOTAK), "P": sorted(k for k in SRC if k not in LEBAR and k not in KOTAK)}
    n = {t: slot.count(t) * papan for t in "LSP"}
    # kelebihan L/S pindah ke P
    for t in "LS":
        kolam["P"] += kolam[t][n[t]:]
        kolam[t] = kolam[t][:n[t]]
    assert len(kolam["P"]) >= n["P"], (len(kolam["P"]), n["P"])
    return [{t: kolam[t][:n[t]][i::papan] for t in "LSP"} for i in range(papan)]


KARTU = {
    "buka": '<div class="kartu"><i>Senja</i><b>2026</b><span></span><em>Terima kasih, 2026</em><small>Pantai Sunari, Selayar</small></div>',
    "tutup": '<div class="kartu"><i>Sampai jumpa di senja</i><b>2027</b><span></span><em>Selamat Tahun Baru</em><small>SunaRi Beach Resort</small></div>',
}


def papan(id_, H, susunan, foto, rnd, kartu=None):
    W = 1200
    blok = []
    baris = [list(b) for b in susunan]
    no = int(id_[-2:]) - 1  # variasi letak foto besar: kiri/kanan, atas/bawah
    if no % 2:
        baris = [b[::-1] for b in baris]
    if no % 4 in (1, 2):
        baris = baris[::-1]
    for b in baris:
        rs = [1 / sum(1 / RASIO[t] for t in c) if isinstance(c, tuple) else RASIO[c] for c in b]
        blok.append((b, rs, W / sum(rs)))
    skala = (H + 110) / sum(h for *_, h in blok)
    y, html, z = -55, [], 0
    foto = {t: v[:] for t, v in foto.items()}
    for b, rs, h in blok:
        x = -60
        for c, r in zip(b, rs):
            w, yy = r * h, y
            geser = rnd.uniform(-26, 26)
            for t in (c if isinstance(c, tuple) else (c,)):
                fh = w / RASIO[t]
                besar = t == "L" and w > 600
                pakai_kartu = kartu and t == "S" and isinstance(c, tuple)
                s = 1.04 if besar else rnd.uniform(1.05, 1.11)
                fw, fhh = w * s, fh * s
                rot = rnd.choice([-1, 1]) * rnd.uniform(1.5, 3.5 if besar else 7)
                cx = x + w / 2 + rnd.uniform(-10, 10)
                cy = yy + fh * skala / 2 + geser
                lapis = 90 if besar else 95 if pakai_kartu else rnd.randint(1, 60)
                isi = KARTU[kartu] if pakai_kartu else f'<img src="senja-2026/.tmp/{foto[t].pop()}-{t}.jpg">'
                if pakai_kartu:
                    rot = -4
                html.append(f'<div class="f" style="left:{cx-fw/2:.0f}px;top:{cy-fhh/2:.0f}px;width:{fw:.0f}px;'
                            f'height:{fhh:.0f}px;z-index:{lapis};transform:rotate({rot:.1f}deg);'
                            f'--g:{rnd.randint(0,100)}%">{isi}</div>')
                yy += fh * skala
            x += w
        y += h * skala
    return f'<section class="s" id="{id_}" style="height:{H}px">{"".join(html)}<div class="kilau"></div></section>'


CSS = """
@font-face{font-family:PF;src:url(../konten-system/brand/fonts/playfair-display-latin-400-normal.woff2)}
@font-face{font-family:PF;font-style:italic;src:url(../konten-system/brand/fonts/playfair-display-latin-400-italic.woff2)}
@font-face{font-family:MS;font-weight:600;src:url(../konten-system/brand/fonts/montserrat-latin-600-normal.woff2)}
*{box-sizing:border-box;margin:0}body{background:#333}
.s{position:relative;width:1080px;overflow:hidden;background:#0d0a09;margin-bottom:40px;isolation:isolate}
.f{position:absolute;overflow:hidden;border-radius:2px;box-shadow:0 0 0 1px rgba(0,0,0,.45),0 10px 22px rgba(0,0,0,.6),0 2px 5px rgba(0,0,0,.5)}
.f img{width:100%;height:100%;display:block;object-fit:cover;filter:contrast(1.05) saturate(1.05) brightness(1.06)}
.f:after{content:"";position:absolute;inset:0;background:radial-gradient(circle at var(--g) 0,rgba(255,240,220,.13),transparent 55%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.13)}
.kilau{position:absolute;inset:0;z-index:99;background:radial-gradient(ellipse at 45% 40%,rgba(255,235,210,.07),transparent 55%,rgba(0,0,0,.2))}
.kartu{width:100%;height:100%;background:#FBF4EC;color:#5A3E31;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:PF;text-align:center}
.kartu i{font-size:32px;line-height:1.1}.kartu b{font-size:104px;font-weight:400;line-height:1.05}
.kartu span{width:56px;height:2px;background:#FF8A5C;margin:16px 0}
.kartu em{font:600 22px MS}.kartu small{font:600 17px MS;margin-top:10px;color:#A67C64}
"""


def main():
    rnd = random.Random(12)
    fokus = {**LEBAR, **KOTAK, **TEGAK}
    out, jobs = [], set()
    for nama, H, sus, n in (("story", 1920, STORY, 6), ("feed", 1350, FEED, 8)):
        for i, f in enumerate(bagi(sus, n)):
            jobs |= {(k, t, fokus.get(k, .55)) for t, v in f.items() for k in v}
            out.append(papan(f"{nama}-{i+1:02d}", H, sus, f, rnd, kartu="buka" if i == 0 else "tutup" if i == n - 1 else None))
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(potong, sorted(jobs)))
    (ROOT / "social/senja_2026.html").write_text(
        f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>' + "\n".join(out))
    print(len(out), "papan,", len({j[0] for j in jobs}), "foto berbeda dari", len(SRC))


main()
