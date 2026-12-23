"""Story IG 10 frame (1080x1920) "Senja minggu lalu" + bahan TikTok, foto asli 7–12 Des 2026.
Ekspor akhir HQ (dipakai untuk ig/): scripts/render_hq.py, lihat CLAUDE.md. Pratinjau cepat:
Jalankan dari konten-system/:
  python3 output/2026-12-14-senja-minggu-lalu-story/build.py
  node output/2026-12-14-senja-minggu-lalu-story/render.js [dsf]
Zona aman story: teks dijauhkan dari ±250 px atas dan ±340 px bawah.
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

M = KS / "mentah/2026-12-senja-minggu-lalu"
ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}  # edit/x.jpg -> (nama mentah, fx, fy), untuk scripts/render_hq.py
WA = "0821-8903-3044"

def foto(nama, fx=.5, fy=.5, size=(2160, 3840), tag=""):
    out = ED / f"{nama}{tag}.jpg"
    if not out.exists():
        im = warna.buka_srgb(M / f"{nama}.jpg")
        im = warna.jernihkan(warna.perkecil(im, size, (fx, fy)), 0.3)
        warna.simpan(im, out, 93)
    REG[f"edit/{out.name}"] = (nama, fx, fy)
    return f"edit/{out.name}"

ARROW = '<path d="{d}" stroke="#FDB15D" stroke-width="4" fill="none" stroke-linecap="round" marker-end="url(#ah)"/>'
def svg(inner):
    return ('<svg class="art" viewBox="0 0 1080 1920" fill="none"><defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" '
            'markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1 L8 5 L1 9" stroke="#FDB15D" stroke-width="1.8" fill="none"/>'
            f'</marker></defs>{inner}</svg>')
def note(t, x, y):
    return f'<div class="note sh" style="left:{x}px;top:{y}px">{t}</div>'
VEIL = "linear-gradient(180deg,rgba(25,13,6,.25) 0%,rgba(25,13,6,.6) 14%,rgba(25,13,6,.3) 30%,rgba(25,13,6,0) 42%,rgba(25,13,6,0) 82%,rgba(25,13,6,.3) 100%)"

def frame(i, src, kicker, h1, h2, sub, extra="", art=""):
    return f'''<div class="s" id="s{i:02d}"><img class="bg" src="{src}" alt=""><div class="veil" style="background:{VEIL}"></div>
<div class="txt sh" style="top:270px"><div class="kick">{kicker}</div><h1>{h1}</h1><h2>{h2}</h2><p>{sub}</p></div>
{extra}{svg(art)}</div>'''

S = []
S.append(f'''<div class="s" id="s01"><img class="bg" src="{foto('09des-1802-matahari-besar')}" alt="">
<div class="veil" style="background:{VEIL}"></div>
<img class="logo" src="../../../assets/logo-sunari-color-dark.png" alt="">
<div class="txt sh" style="top:400px"><div class="kick">#SenjaMingguLalu · 7–12 Des</div><div class="dash"></div>
<h1 class="xl">Minggu lalu?</h1><h2 class="xl">langit jadi jingga</h2>
<p>Foto asli dari pantai SunaRi.<br>Ketuk, lihat sendiri jamnya.</p></div>
{note("Tepat di<br>garis laut", 720, 1250)}{svg(ARROW.format(d="M720 1240 q-40 -150 -130 -250"))}</div>''')

S.append(f'''<div class="s cream" id="s02"><div class="ctxt"><div class="kick dk">Yang kami lihat minggu lalu</div>
<h1 class="dk">Jangan pulang dulu</h1><h2 class="dk">setelah matahari tenggelam</h2></div>
<img class="frame" src="{foto('09des-1814-awan-pulau', .5, .42, size=(1872, 1500), tag='-bingkai')}" alt="">
<div class="rows">
<div class="row"><b>18.05</b><span><em>Matahari tenggelam</em>Rabu, 9 Des, dihitung untuk pantai SunaRi</span></div>
<div class="row hi"><b>18.13</b><span><em>Awan menyala jingga</em>Delapan menit kemudian (foto di atas)</span></div>
<div class="row"><b>18.29</b><span><em>Blue hour, lampu menyala</em>Langit masih berwarna 24 menit kemudian</span></div>
</div></div>''')

S.append(frame(3, foto('12des-1735-pohon-kayak', .45, .6), "Sabtu, 12 Des · 17.35 WITA", "Golden hour", "di bawah ketapang",
    "Kayak dan pelampung sudah menunggu di pasir."))
S.append(frame(4, foto('07des-1747-ayunan-raksasa', .45, .55), "Senin, 7 Des · 17.47 WITA", "Berayun", "menghadap laut",
    "Ayunan raksasa, gratis untuk tamu."))
S.append(frame(5, foto('07des-1800-tamu-memotret-matahari', .45, .7), "Senin, 7 Des · 18.00 WITA", "Semua ingin", "menyimpannya",
    "Jalur cahaya lurus sampai ke kaki."))
S.append(frame(6, foto('09des-1802-berdua-bawah-tirai', .5, .55), "Rabu, 9 Des · 18.02 WITA", "Berdua,", "menghadap laut",
    "Kursi kayu, tirai, dan matahari bulat."))
S.append(frame(7, foto('09des-1803-tiga-kayak-matahari', .8, .5), "Rabu, 9 Des · 18.03 WITA", "Masih sempat", "mendayung",
    "Tiga kayak, satu cakrawala."))
S.append(frame(8, foto('11des-1805-tamu-resto-tirai', .5, .5), "Jumat, 11 Des · 18.05 WITA", "Matahari", "menyentuh laut",
    "Minuman dingin, kursi menghadap barat."))
S.append(frame(9, foto('09des-1820-dua-kayak', .55, .5), "Rabu, 9 Des · 18.20 WITA", "Pelan-pelan", "pulang ke pantai",
    "Langit ungu, air setenang kaca."))

S.append(f'''<div class="s" id="s10"><img class="bg" src="{foto('09des-1829-blue-hour-gazebo', .5, .5)}" alt="">
<div class="veil" style="background:{VEIL}"></div>
<div class="txt sh" style="top:270px"><div class="kick">Rabu, 9 Des · 18.29 WITA</div>
<h1>Minggu ini,</h1><h2>giliranmu?</h2><p>Senja 14–20 Des sekitar 18.07–18.10 WITA.<br>Simpan dulu, lalu ajak orang tersayang.</p></div>
<div class="card">
 <div class="svc">
  <div>Bungalow<br>Tepi Pantai</div><span class="sep"></span><div>Bajoy<br>Beach Resto</div><span class="sep"></span>
  <div>Sewa<br>Kayak</div><span class="sep"></span><div>Senja<br>Dinner</div>
 </div>
 <div class="cfoot"><div class="tag">Tempat senja pulang</div>
  <div class="btn"><svg viewBox="0 0 32 32" fill="#5A3E31"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6z"/></svg>WhatsApp {WA}</div></div>
</div></div>''')

def tandai(html):
    """Tandai foto latar dengan file mentah + fokus, agar render_hq.py memakai resolusi penuh."""
    for src, (nama, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="mentah/2026-12-senja-minggu-lalu/{nama}.jpg" data-fx="{fx}" data-fy="{fy}"')
    return html
S = [tandai(x) for x in S]
CSS = (H / "gaya.css").read_text()
(H / "story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{CSS}</style></head><body>\n' + "\n".join(S) + "\n</body></html>")
print(len(S), "frame")
