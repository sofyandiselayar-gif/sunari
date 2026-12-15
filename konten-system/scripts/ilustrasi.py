"""Ilustrasi sketsa pensil (garis tangan hitam di kertas peach, satu aksen matahari oranye) untuk slide tanpa foto.
Digambar sendiri sebagai SVG; gaya mengikuti contoh dari pemilik akun (bukan salinan gambar itu)."""
import random

TINTA = "#2E2622"
OREN = "#EE6A3C"
LAUT = "#B9AEA3"

DEFS = f'''<defs>
<filter id="pensil" x="-5%" y="-5%" width="110%" height="110%">
 <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="3.2"/></filter>
<filter id="butir" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="8" result="t"/>
 <feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.1 1.05" result="a"/>
 <feComposite in="SourceGraphic" in2="a" operator="in"/></filter>
</defs>'''


def _garis(d, w=2.4, op=.9, ganda=True):
    """Satu goresan + goresan kedua sedikit bergeser (kesan pensil)."""
    s = f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
    if ganda:
        s += f'<path d="{d}" transform="translate(1.6 1.1)" fill="none" stroke="{TINTA}" stroke-width="{w * .55}" stroke-linecap="round" opacity="{op * .45}"/>'
    return s


def _rambut(cx, cy, rx, ry, n=80, seed=3):
    """Helai rambut dari ubun-ubun mengalir ke bawah (kepala dilihat dari belakang)."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        t = r.uniform(-1, 1)
        x0, y0 = cx + t * rx * .35 + r.uniform(-4, 4), cy - ry * .8 + r.uniform(0, 10)
        x1 = cx + t * rx * (1.0 + r.uniform(0, .18))
        y1 = cy + ry * r.uniform(.35, .85)
        kx, ky = cx + t * rx * 1.15, cy - ry * .2
        out.append(f"M{x0:.1f} {y0:.1f} Q{kx:.1f} {ky:.1f} {x1:.1f} {y1:.1f}")
    return f'<path d="{" ".join(out)}" fill="none" stroke="{TINTA}" stroke-width="1.5" stroke-linecap="round" opacity=".8"/>'


def _laut(x0, x1, y0, y1):
    ombak = "".join(_garis(f"M{a} {b} q{(c - a) / 2} -6 {c - a} 0", 2.6 if k == 0 else 2, .8, False)
                    for k, (a, b, c) in enumerate([(x0 + 40, y0 + 52, x0 + 300), (x0 + 30, y0 + 84, x0 + 230),
                                                   (x1 - 260, y0 + 70, x1 - 60)]))
    return (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{LAUT}" opacity=".55" filter="url(#butir)"/>'
            + _garis(f"M{x0} {y0} L{x1} {y0}", 1.6, .55, False) + ombak)


def _matahari(cx, cy, r, tenggelam=False, pantul_ada=True):
    if tenggelam:  # setengah, terpotong cakrawala
        badan = f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy} Z" fill="{OREN}" filter="url(#butir)"/>'
    else:
        badan = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{OREN}" filter="url(#butir)"/>'
    pantul = (f'<path d="M{cx - 22} {cy + (14 if tenggelam else r + 12)} h30 M{cx + 4} {cy + (26 if tenggelam else r + 24)} h22" '
              f'stroke="{OREN}" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
    return badan + (pantul if pantul_ada else "")


def senja_terlewat(w=952, h=430):
    """Slide masalah: jendela ke laut, matahari sudah setengah tenggelam, koper masih berdiri menunggu."""
    hz = 205
    jendela = (_garis("M118 22 L836 18", 2.6) + _garis("M126 22 L130 330", 2.4) + _garis("M828 20 L832 330", 2.4)
               + _garis("M812 26 L815 326", 1.6, .6, False) + _garis("M104 330 L850 334", 2.6) + _garis("M110 346 L846 348", 1.8, .7))
    isi = (f'<clipPath id="kaca"><rect x="130" y="22" width="698" height="306"/></clipPath>'
           f'<g clip-path="url(#kaca)">{_matahari(400, hz, 46, True)}{_laut(130, 830, hz, 328)}</g>')
    # koper berdiri di depan jendela
    kx, ky, kw, kh = 560, 220, 150, 182
    koper = (f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="18" fill="#F3CDAA"/>'
             + _garis(f"M{kx + 18} {ky} h{kw - 36} q18 0 18 18 v{kh - 36} q0 18 -18 18 h-{kw - 36} q-18 0 -18 -18 v-{kh - 36} q0 -18 18 -18 Z", 2.6)
             + _garis(f"M{kx + 50} {ky} v-44 h50 v44", 2.4)
             + _garis(f"M{kx + 45} {ky + 22} v{kh - 44} M{kx + kw - 45} {ky + 22} v{kh - 44}", 1.8, .7, False)
             + _garis(f"M{kx + 22} {ky + kh + 4} v10 M{kx + kw - 22} {ky + kh + 4} v10", 3, .9, False)
             + f'<circle cx="{kx + 22}" cy="{ky + kh + 16}" r="6" fill="{TINTA}"/><circle cx="{kx + kw - 22}" cy="{ky + kh + 16}" r="6" fill="{TINTA}"/>'
             + _garis(f"M{kx + kw - 30} {ky + 30} l26 18 v32 l-20 -6 Z", 1.8, .8, False))
    lantai = _garis(f"M40 {ky + kh + 24} L{w - 40} {ky + kh + 20}", 2.2) + _garis(f"M90 {ky + kh + 40} L{w - 120} {ky + kh + 38}", 1.4, .5, False)
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block;overflow:visible">{DEFS}'
            f'<g filter="url(#pensil)">{isi}{jendela}{lantai}{koper}</g></svg>')


def _orang(px, base):
    """Seseorang duduk dilihat dari belakang; base = alas duduk."""
    tepi = (f"M{px - 88} {base} C{px - 98} {base - 50} {px - 98} {base - 98} {px - 76} {base - 114} "
            f"C{px - 56} {base - 128} {px - 30} {base - 134} {px} {base - 134} "
            f"C{px + 30} {base - 134} {px + 56} {base - 128} {px + 76} {base - 114} "
            f"C{px + 98} {base - 98} {px + 98} {base - 50} {px + 88} {base}")
    badan = f'<path d="{tepi} Z" fill="#F3CDAA"/>'
    garis_badan = (_garis(tepi, 2.6)
                   + _garis(f"M{px - 24} {base - 133} q24 12 48 0", 2)  # kerah
                   + _garis(f"M{px - 70} {base - 104} q-6 50 4 98 M{px + 70} {base - 104} q6 50 -4 98", 1.8, .75, False)  # lengan
                   + _garis(f"M{px - 30} {base - 90} q-6 40 0 80 M{px + 24} {base - 96} q10 44 4 88", 1.3, .5, False))  # lipatan baju
    leher = _garis(f"M{px - 12} {base - 134} v-14 M{px + 12} {base - 134} v-14", 2)
    hy = base - 184
    kepala = (f'<ellipse cx="{px}" cy="{hy}" rx="40" ry="44" fill="#3A302B" opacity=".28"/>'
              + _rambut(px, hy, 40, 44, 110, 5)
              + _garis(f"M{px - 40} {hy + 4} C{px - 44} {hy - 34} {px - 22} {hy - 46} {px} {hy - 45} "
                       f"C{px + 24} {hy - 46} {px + 46} {hy - 32} {px + 41} {hy + 6} C{px + 38} {hy + 26} {px + 34} {hy + 36} {px + 24} {hy + 40}", 2.2)
              + _garis(f"M{px - 40} {hy + 4} C{px - 38} {hy + 24} {px - 34} {hy + 34} {px - 24} {hy + 40}", 2.2))
    return badan + garis_badan + leher + kepala


def _svg(w, h, isi, tampil_w=None):
    tw = tampil_w or w
    th = round(h * tw / w)
    return (f'<svg viewBox="0 0 {w} {h}" width="{tw}" height="{th}" style="display:block;overflow:visible">{DEFS}'
            f'<g filter="url(#pensil)">{isi}</g></svg>')


def di_atas_koper(tampil_w=952):
    """Hook: baru tiba, duduk di atas koper di tepi pantai menatap senja (sebelum tahu 5 hal)."""
    w, h, hz = 760, 450, 220
    kx, ky, kw, kh = 420, 300, 230, 104  # koper rebah
    koper = (f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="16" fill="#F3CDAA"/>'
             + _garis(f"M{kx + 16} {ky} h{kw - 32} q16 0 16 16 v{kh - 32} q0 16 -16 16 h-{kw - 32} q-16 0 -16 -16 v-{kh - 32} q0 -16 16 -16 Z", 2.6)
             + _garis(f"M{kx + kw} {ky + 30} h22 v44 h-22", 2.4)  # pegangan di sisi
             + _garis(f"M{kx + 14} {ky + 34} h{kw - 28} M{kx + 14} {ky + 70} h{kw - 28}", 1.6, .6, False)
             + f'<circle cx="{kx + 26}" cy="{ky + kh + 10}" r="7" fill="{TINTA}"/><circle cx="{kx + kw - 26}" cy="{ky + kh + 10}" r="7" fill="{TINTA}"/>'
             + _garis(f"M{kx + 40} {ky + 8} l-10 34 l22 6 l6 -22", 1.8, .8, False))  # label bagasi
    pasir = (_garis(f"M20 {ky + kh + 18} L{w - 20} {ky + kh + 14}", 2.4) + _garis(f"M90 {ky + kh + 36} L{w - 140} {ky + kh + 34}", 1.4, .5, False))
    sandal = _garis(f"M150 {ky + kh} q18 -8 40 -2 q-18 10 -40 2 M196 {ky + kh + 4} q18 -8 40 -2 q-18 10 -40 2", 1.8, .8, False)
    isi = (_matahari(210, hz - 46, 44) + _laut(20, w - 20, hz, ky + 40) + pasir + sandal + koper + _orang(kx + kw / 2 - 6, ky + 4))
    return _svg(w, h, isi, tampil_w)


def tenang_di_pantai(w=952, h=400):
    """Slide ringkasan: seseorang duduk di pasir dari belakang, menikmati senja; tanpa jendela."""
    hz = 200
    px, base = 640, 352
    cangkir = (_garis(f"M{px + 120} {base - 22} h34 l-5 28 h-24 Z", 2.2) + _garis(f"M{px + 154} {base - 16} q14 2 10 14 q-4 6 -12 4", 1.8)
               + _garis(f"M{px + 130} {base - 34} q-6 -8 2 -16 M{px + 142} {base - 36} q-6 -8 2 -16", 1.4, .55, False))
    pasir = (_garis(f"M30 {base + 2} L{w - 30} {base - 2}", 2.4) + _garis(f"M120 {base + 22} L{w - 160} {base + 20}", 1.4, .5, False)
             + _garis(f"M60 {base - 40} q60 -14 150 -6", 1.4, .45, False))
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block;overflow:visible">{DEFS}'
            f'<g filter="url(#pensil)">{_matahari(300, hz - 40, 40)}{_laut(20, w - 20, hz, base - 50)}{pasir}{_orang(px, base)}{cangkir}</g></svg>')


def menunggu_checkin(tampil_w=952):
    """Hari pertama: duduk di atas koper menunggu check-in; jam dinding, jendela ke laut, matahari masih tinggi."""
    w, h = 760, 470
    hz = 190
    jendela = (_garis("M50 26 L452 22", 2.4) + _garis("M56 26 L58 286", 2.2) + _garis("M446 24 L448 286", 2.2)
               + _garis("M250 26 L251 286", 1.6, .7, False) + _garis("M40 288 L462 290", 2.4))
    kaca = (f'<clipPath id="kaca2"><rect x="58" y="26" width="388" height="260"/></clipPath>'
            f'<g clip-path="url(#kaca2)">{_matahari(150, 92, 30, pantul_ada=False)}{_laut(58, 446, hz, 286)}</g>')
    jx, jy, jr = 690, 64, 42  # jam dinding: jarum menunjuk ±11.00 (check-in 14.00)
    jam = (f'<circle cx="{jx}" cy="{jy}" r="{jr}" fill="#F3CDAA"/>'
           + _garis(f"M{jx - jr} {jy} a{jr} {jr} 0 1 0 {2 * jr} 0 a{jr} {jr} 0 1 0 -{2 * jr} 0", 2.6)
           + "".join(_garis(f"M{jx} {jy - jr + 6} v7", 2, .8, False).replace(f'd="M{jx}', f'transform="rotate({a} {jx} {jy})" d="M{jx}') for a in range(0, 360, 30))
           + _garis(f"M{jx} {jy} L{jx - 14} {jy - 22}", 3.2, .95, False) + _garis(f"M{jx} {jy} L{jx} {jy - 36}", 2.2, .95, False)
           + f'<circle cx="{jx}" cy="{jy}" r="4" fill="{TINTA}"/>')
    kx, ky, kw, kh = 440, 318, 230, 104
    koper = (f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="16" fill="#F3CDAA"/>'
             + _garis(f"M{kx + 16} {ky} h{kw - 32} q16 0 16 16 v{kh - 32} q0 16 -16 16 h-{kw - 32} q-16 0 -16 -16 v-{kh - 32} q0 -16 16 -16 Z", 2.6)
             + _garis(f"M{kx + kw} {ky + 30} h22 v44 h-22", 2.4)
             + _garis(f"M{kx + 14} {ky + 34} h{kw - 28} M{kx + 14} {ky + 70} h{kw - 28}", 1.6, .6, False)
             + f'<circle cx="{kx + 26}" cy="{ky + kh + 10}" r="7" fill="{TINTA}"/><circle cx="{kx + kw - 26}" cy="{ky + kh + 10}" r="7" fill="{TINTA}"/>')
    tas = (f'<rect x="300" y="{ky + 40}" width="110" height="74" rx="12" fill="#F3CDAA"/>'
           + _garis(f"M312 {ky + 40} h86 q12 0 12 12 v50 q0 12 -12 12 h-86 q-12 0 -12 -12 v-50 q0 -12 12 -12 Z", 2.2)
           + _garis(f"M330 {ky + 40} q25 -36 50 0", 2))
    lantai = _garis(f"M20 {ky + kh + 18} L{w - 20} {ky + kh + 14}", 2.4) + _garis(f"M90 {ky + kh + 36} L{w - 140} {ky + kh + 34}", 1.4, .5, False)
    return _svg(w, h, kaca + jendela + jam + lantai + tas + koper + _orang(kx + kw / 2 - 6, ky + 4), tampil_w)
