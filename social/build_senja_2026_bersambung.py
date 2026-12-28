"""Senja 2026 versi BERSAMBUNG: hanya foto, tanpa teks. Semua 83 foto, masing-masing satu kali.

- carousel: satu panorama 10800x1350 dipotong jadi 10 slide yang menyambung saat digeser.
- grid: satu gambar 3240x4320 dipotong jadi 9 postingan 3:4 untuk grid profil 3x3.
Pakai: python3 social/build_senja_2026_bersambung.py && node social/render_senja_2026_bersambung.js
"""
import random
from concurrent.futures import ThreadPoolExecutor
from build_senja_2026 import (CSS, C_8, C_9, KOTAK, LEBAR, LEBAR_C, RASIO, ROOT, SRC, TEGAK, bagi, potong)

A, C = C_9, C_8
B = [["L", "P"], ["P", "P"], ["P", "P", "P"]]
D = [["P", "P", "P"], ["L", "P"]]
E = [["L"], ["P", "P", "P"], ["L", "P"]]
F = [["P", "L"], ["L", "P"]]
# Selebar 3 postingan; urutannya dipilih supaya ada foto yang melintasi tiap batas postingan.
G = [["P", "P", "L", "P", ("L", "L"), "P", "P", "P"],
     [("L", "L"), "L", "P", "P", "P", "P", "P", "P"],
     ["P", "P", "L", "P", ("L", "L"), "P", "P", "P"]]


def r_blok(c):
    return 1 / sum(1 / RASIO[t] for t in c) if isinstance(c, tuple) else RASIO[c]


def tinggi(blok):
    """Tinggi blok untuk lebar 1."""
    return sum(1 / sum(r_blok(c) for c in b) for b in blok)


def kanvas(id_, W, H, strip, rnd):
    """strip: daftar baris besar, tiap baris besar berisi blok berdampingan dengan tinggi sama."""
    semua = [b for s in strip for b in s]
    foto = iter(bagi(semua, LEBAR_C, []))
    fokus = {**LEBAR, **KOTAK, **TEGAK}
    hs = [(W + 50) / sum(1 / tinggi(b) for b in s) for s in strip]
    skala = (H + 40) / sum(hs)
    print(id_, "regang", round(skala, 3))
    html, jobs, y0 = [], [], -20
    for s, h in zip(strip, hs):
        x0 = -25
        for blok in s:
            ft, w = next(foto), h / tinggi(blok)
            baris = [b[::rnd.choice([1, -1])] for b in blok]
            rnd.shuffle(baris)
            y = y0
            for b in baris:
                rs = [r_blok(c) for c in b]
                rh, x = w / sum(rs), x0
                for c, r in zip(b, rs):
                    cw, yy, geser = r * rh, y, rnd.uniform(-14, 14)
                    for t in (c if isinstance(c, tuple) else (c,)):
                        fh = cw / RASIO[t] * skala
                        k = ft[t].pop()
                        jobs.append((k, t, fokus.get(k, .55)))
                        besar = t == "L" and cw > 520
                        z = 1.03 if besar else rnd.uniform(1.04, 1.08)
                        rot = rnd.choice([-1, 1]) * rnd.uniform(1.5, 2.5 if besar else 4.5)
                        html.append(
                            f'<div class="f" style="left:{x + cw/2 - cw*z/2:.0f}px;top:{yy + fh/2 + geser - fh*z/2:.0f}px;'
                            f'width:{cw*z:.0f}px;height:{fh*z:.0f}px;z-index:{90 if besar else rnd.randint(1, 60)};'
                            f'transform:rotate({rot:.1f}deg);--g:{rnd.randint(0, 100)}%">'
                            f'<img src="senja-2026/.tmp/{k}-{t}.jpg"></div>')
                        yy += fh
                    x += cw
                y += rh * skala
            x0 += w
        y0 += h * skala
    assert sorted(j[0] for j in jobs) == sorted(SRC), "tiap foto harus muncul tepat satu kali"
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(potong, jobs))
    return f'<section class="s" id="{id_}" style="width:{W}px;height:{H}px">{"".join(html)}</section>'


rnd = random.Random(26)
out = [kanvas("carousel", 10800, 1350, [[A, B, C, F, A, B, A, E, C, B, A]], rnd),
       kanvas("grid", 3240, 4320, [[G], [D, A, B, C], [G]], rnd)]
(ROOT / "social/senja_2026_bersambung.html").write_text(
    f'<!doctype html><meta charset="utf-8"><style>{CSS} .s{{margin:0}}</style>' + "\n".join(out))
