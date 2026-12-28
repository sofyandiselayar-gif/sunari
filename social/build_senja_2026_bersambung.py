"""Senja 2026 versi BERSAMBUNG. Semua 83 foto, masing-masing satu kali.

- carousel: satu panorama 10800x1350 dipotong jadi 10 slide yang menyambung saat digeser.
- teks: sama seperti carousel, 11 slide, dengan kartu hook di slide 1 & penutup di slide 11.
- story: panorama 10800x1920 dipotong jadi 10 story, hanya foto.
- grid: satu gambar 3240x4320 dipotong jadi 9 postingan 3:4 untuk grid profil 3x3.
Pakai: python3 social/build_senja_2026_bersambung.py && node social/render_senja_2026_bersambung.js
"""
import random
from concurrent.futures import ThreadPoolExecutor
from build_senja_2026 import (CSS, C_8, C_9, KOTAK, LEBAR, LEBAR_C, LEBAR_S, RASIO, ROOT, S_8, S_9,
                              SRC, TEGAK, bagi, potong)

A, C = C_9, C_8
B = [["L", "P"], ["P", "P"], ["P", "P", "P"]]
D = [["P", "P", "P"], ["L", "P"]]
E = [["L"], ["P", "P", "P"], ["L", "P"]]
F = [["P", "L"], ["L", "P"]]
# Blok tinggi untuk story.
H1 = [["L"], ["P", "P"], ["L", "P"]]
Q = [["P", "P", "P"], ["L", "P"], ["P", "P", "P"], ["P", ("L", "L"), "P"]]
# Selebar 3 postingan; urutannya dipilih supaya ada foto yang melintasi tiap batas postingan.
G = [["P", "P", "L", "P", ("L", "L"), "P", "P", "P"],
     [("L", "L"), "L", "P", "P", "P", "P", "P", "P"],
     ["P", "P", "L", "P", ("L", "L"), "P", "P", "P"]]


# Slide teks: K = kartu besar, tidak menutupi foto mana pun.
RASIO["K"] = 1.12
BUKA = [["K", "P"], ["P", "P", "P"]]
TUTUP = [["P", "P", "P"], ["P", "K"]]
KARTU = {
    "buka": '<div class="k"><img src="../assets/logo-sunari-color.png"><i>Senja tahun<br>2026.</i><b>83 senja dari satu pantai.<br>Mana favoritmu?</b><span></span><em>Geser pelan-pelan &rarr;</em></div>',
    "tutup": '<div class="k"><img src="../assets/logo-sunari-color.png"><i>Mari sambut<br>tahun 2027.</i><b>Senja pertamanya, semoga<br>kita nikmati bersama.</b><span></span><em>WhatsApp 0821-8903-3044</em></div>',
}
CSS_K = """
.k{width:100%;height:100%;background:#FBF4EC;color:#5A3E31;display:flex;flex-direction:column;justify-content:center;padding:0 70px;font-family:PF}
.f .k img{width:230px;height:auto;filter:none;margin:0 0 20px -6px}
.logo{position:absolute;z-index:96;background:#FBF4EC;border-radius:2px;padding:34px 40px;box-shadow:0 0 0 1px rgba(0,0,0,.3),0 12px 26px rgba(0,0,0,.6)}
.logo img{display:block;width:400px}
.k i{font-size:104px;line-height:1.08}.k b{font-size:50px;font-weight:400;line-height:1.25;margin-top:20px}
.k span{width:90px;height:4px;background:#FF8A5C;margin:26px 0 22px}.k em{font:600 32px MS;color:#A67C64}
"""


def r_blok(c):
    return 1 / sum(1 / RASIO[t] for t in c) if isinstance(c, tuple) else RASIO[c]


def tinggi(blok):
    """Tinggi blok untuk lebar 1."""
    return sum(1 / sum(r_blok(c) for c in b) for b in blok)


def kanvas(id_, W, H, strip, rnd, lebar=LEBAR_C, logo=()):
    """strip: daftar baris besar, tiap baris besar berisi blok berdampingan dengan tinggi sama."""
    semua = [b for s in strip for b in s]
    foto = iter(bagi(semua, lebar, []))
    fokus = {**LEBAR, **KOTAK, **TEGAK}
    hs = [(W + 50) / sum(1 / tinggi(b) for b in s) for s in strip]
    skala = (H + 40) / sum(hs)
    print(id_, "regang", round(skala, 3))
    html, jobs, y0 = [], [], -20
    for s, h in zip(strip, hs):
        x0 = -25
        for blok in s:
            ft, w = next(foto), h / tinggi(blok)
            if blok in (BUKA, TUTUP):
                baris = blok
            else:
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
                        if t == "K":
                            html.append(f'<div class="f" style="left:{x + 45:.0f}px;top:{yy + 45:.0f}px;width:{cw - 60:.0f}px;'
                                        f'height:{fh - 60:.0f}px;z-index:95;transform:rotate(-2deg)">'
                                        f'{KARTU["buka" if blok is BUKA else "tutup"]}</div>')
                            continue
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
    for x, y, rot in logo:  # titik tengah kartu logo
        html.append(f'<div class="logo" style="left:{x - 240}px;top:{y - 135}px;transform:rotate({rot}deg)">'
                    '<img src="../assets/logo-sunari-color.png"></div>')
    return f'<section class="s" id="{id_}" style="width:{W}px;height:{H}px">{"".join(html)}</section>'


rnd = random.Random(26)
out = [kanvas("carousel", 10800, 1350, [[A, B, C, F, A, B, A, E, C, B, A]], rnd),
       kanvas("grid", 3240, 4320, [[G], [D, A, B, C], [G]], rnd),
       kanvas("teks", 11880, 1350, [[BUKA, A, C, A, C, B, C, A, C, A, TUTUP]], rnd),
       kanvas("story", 10800, 1920, [[S_9, H1, S_9, S_8, Q, S_9, S_8, S_9, H1, S_9]], rnd, LEBAR_S,
              logo=[(540, 930, -3), (9720 + 560, 1010, 3)])]
(ROOT / "social/senja_2026_bersambung.html").write_text(
    f'<!doctype html><meta charset="utf-8"><style>{CSS}{CSS_K} .s{{margin:0}}</style>' + "\n".join(out))
