"""Sampul sorotan (highlight) IG "Tahun Baru" 1080x1920, mengikuti gaya sorotan akun yang sudah ada
(../social/build_highlights2.py: latar krem #FBF4EC, cincin & ikon garis Driftwood #A67C64, label Playfair).
Jalankan dari konten-system/:
  python3 output/2026-12-15-sorotan-tahun-baru/build.py
  python3 scripts/render_hq.py output/2026-12-15-sorotan-tahun-baru/sorotan.html output/2026-12-15-sorotan-tahun-baru/ig --ukuran 1080x1920
"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
D = "#A67C64"
S = f'fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'

# kembang api kecil di atas matahari terbenam di garis laut
SINAR = "".join(
    f'<line x1="{100 + 13 * c:.1f}" y1="{56 + 13 * s:.1f}" x2="{100 + 30 * c:.1f}" y2="{56 + 30 * s:.1f}"/>'
    for c, s in [(1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)])
IKON = f'''<g {S}>{SINAR}</g><circle cx="100" cy="56" r="5" fill="{D}"/>
<g fill="{D}"><circle cx="146" cy="36" r="4"/><circle cx="54" cy="34" r="3.5"/><circle cx="158" cy="78" r="3"/></g>
<path d="M70 124 A30 30 0 0 1 130 124 Z" fill="{D}"/>
<g {S}><line x1="38" y1="124" x2="162" y2="124"/></g>'''


def sampul(id_, label, ukuran=44, jarak=4):
    teks = f'<text x="100" y="170" text-anchor="middle" font-family="Playfair" font-size="{ukuran}" letter-spacing="{jarak}" fill="{D}" style="font-variant-numeric:lining-nums">{label}</text>'
    return f'<div class="s" id="{id_}"><div class="ring"><svg viewBox="0 0 200 200" width="620" height="620">{IKON}{teks}</svg></div></div>'


CSS = """@font-face{font-family:Playfair;src:url(../../brand/fonts/playfair-display-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box} body{background:#ddd}
.s{width:1080px;height:1920px;background:#FBF4EC;display:flex;align-items:center;justify-content:center;margin-bottom:20px;position:relative}
.ring{width:860px;height:860px;border:7px solid #A67C64;border-radius:50%;display:flex;align-items:center;justify-content:center}"""
html = (sampul("a-2027", "2027") + sampul("b-tahun-baru", "TAHUN BARU", 26, 3) +
        sampul("c-event", "EVENT", 34, 6) + sampul("d-event-2027", "EVENT 2027", 28, 4))
(H / "sorotan.html").write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
print("->", H / "sorotan.html")
