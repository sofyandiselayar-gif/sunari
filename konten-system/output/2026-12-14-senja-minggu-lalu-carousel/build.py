"""Carousel feed 15 slide "Senja Minggu Lalu" (1080x1350), gaya poster ilustrasi garis ala SunaRi.
Foto asli 7–12 Des 2026 (jam dari EXIF kamera) di mentah/2026-12-senja-minggu-lalu/.
Ekspor akhir HQ (dipakai untuk ig/): scripts/render_hq.py, lihat CLAUDE.md. Pratinjau cepat:
Jalankan dari konten-system/:
  python3 output/2026-12-14-senja-minggu-lalu-carousel/build.py
  node output/2026-12-14-senja-minggu-lalu-carousel/render.js
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

M = KS / "mentah/2026-12-senja-minggu-lalu"
ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}  # edit/x.jpg -> (nama mentah, fx, fy), untuk scripts/render_hq.py
N = 15
WA = "0821-8903-3044"

# (file mentah, fokus x,y, crop awal opsional x0,y0,x1,y1 dalam proporsi)
def foto(nama, fx=.5, fy=.5, crop=None, size=(2160, 2700)):
    out = ED / f"{nama}.jpg"
    if not out.exists():
        im = warna.buka_srgb(M / f"{nama}.jpg")
        if crop:
            w, h = im.size
            im = im.crop((round(crop[0] * w), round(crop[1] * h), round(crop[2] * w), round(crop[3] * h)))
        im = warna.jernihkan(warna.perkecil(im, size, (fx, fy)), 0.3)
        warna.simpan(im, out, 93)
    REG[f"edit/{out.name}"] = (nama, fx, fy)
    return f"edit/{out.name}"

ARROW = '<path d="{d}" stroke="#FDB15D" stroke-width="4" fill="none" stroke-linecap="round" marker-end="url(#ah)"/>'
SPARK = '<g stroke="#FDB15D" stroke-width="3.5" stroke-linecap="round">{}</g>'

def spark(x, y, r=1):
    """Tiga garis kecil 'berkilau' (ala contoh) di sekitar titik, tidak menutupi objek."""
    return SPARK.format(f'<path d="M{x-22*r} {y-10*r} l-16 -10"/><path d="M{x-6*r} {y-26*r} l-4 -18"/><path d="M{x+14*r} {y-20*r} l10 -14"/>')

def svg(inner):
    return ('<svg class="art" viewBox="0 0 1080 1350" fill="none"><defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" '
            'markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1 L8 5 L1 9" stroke="#FDB15D" stroke-width="1.8" fill="none"/>'
            f'</marker></defs>{inner}</svg>')

def foot(i, geser=True):
    kanan = f'{i:02d} / {N}' + ('&nbsp;&nbsp;·&nbsp;&nbsp;Geser →' if geser else '')
    return f'<div class="foot"><span>SunaRi · Selayar</span><span>{kanan}</span></div>'

def note(t, x, y, align="left"):
    return f'<div class="note sh" style="left:{x}px;top:{y}px;text-align:{align}">{t}</div>'

def slide_foto(i, src, kicker, h1, h2, sub, pos="top", notes="", art="", veil=None):
    if pos == "mid":
        blok = f'<div class="txt sh" style="top:470px">'
        v = veil or "linear-gradient(180deg,rgba(25,13,6,0) 30%,rgba(25,13,6,.35) 45%,rgba(25,13,6,.35) 62%,rgba(25,13,6,0) 72%)"
    elif pos == "top":
        blok = f'<div class="txt sh" style="top:96px">'
        v = veil or "linear-gradient(180deg,rgba(25,13,6,.62) 0%,rgba(25,13,6,.3) 30%,rgba(25,13,6,0) 46%,rgba(25,13,6,0) 80%,rgba(25,13,6,.35) 100%)"
    else:
        blok = f'<div class="txt sh" style="bottom:124px">'
        v = veil or "linear-gradient(0deg,rgba(25,13,6,.72) 0%,rgba(25,13,6,.42) 24%,rgba(25,13,6,0) 44%)"
    return f'''<div class="s" id="s{i:02d}"><img class="bg" src="{src}" alt=""><div class="veil" style="background:{v}"></div>
{blok}<div class="kick">{kicker}</div><h1>{h1}</h1><h2>{h2}</h2><p>{sub}</p></div>
{notes}{svg(art)}{foot(i)}</div>'''

S = []

# 01 HOOK
S.append(f'''<div class="s" id="s01"><img class="bg" src="{foto('09des-1802-matahari-besar', .5, .5)}" alt="">
<div class="veil" style="background:linear-gradient(180deg,rgba(25,13,6,.6) 0%,rgba(25,13,6,.25) 34%,rgba(25,13,6,0) 48%,rgba(25,13,6,0) 85%,rgba(25,13,6,.3) 100%)"></div>
<img class="logo" src="../../../assets/logo-sunari-color-dark.png" alt="">
<div class="note sh" style="right:64px;top:64px;text-align:right">Senja kita,<br>cerita kita</div>
<div class="txt sh" style="top:210px"><div class="kick">#SenjaMingguLalu · 7–12 Des</div>
<div class="dash"></div><h1 class="xl">Minggu lalu?</h1><h2 class="xl">langit jadi jingga</h2>
<p>Foto asli dari pantai SunaRi.<br>Geser, lihat sendiri jamnya.</p></div>
{note("Tepat di<br>garis laut", 760, 900)}
{svg('<path d="M820 152 q70 -10 196 -18" stroke="#FDB15D" stroke-width="4" stroke-linecap="round"/>' + ARROW.format(d="M780 900 q-60 -50 -130 -170"))}
{foot(1)}</div>''')

# 02 INSIGHT (berbingkai)
S.append(f'''<div class="s cream" id="s02"><div class="ctxt"><div class="kick dk">Yang kami lihat minggu lalu</div>
<h1 class="dk">Jangan pulang dulu</h1><h2 class="dk">setelah matahari tenggelam</h2></div>
<img class="frame" src="{foto('09des-1814-awan-pulau', .5, .42, size=(1872, 1040))}" alt="">
<div class="rows">
<div class="row"><b>18.05</b><span><em>Matahari tenggelam</em>Rabu, 9 Des, dihitung untuk pantai SunaRi</span></div>
<div class="row hi"><b>18.13</b><span><em>Awan menyala jingga</em>Delapan menit kemudian (foto di atas)</span></div>
<div class="row"><b>18.29</b><span><em>Blue hour, lampu menyala</em>Langit masih berwarna 24 menit kemudian</span></div>
</div>{foot(2)}</div>''')

# 03–14 urut jam sore (hanya 7–12 Des, jam asli dari kamera)
S.append(slide_foto(3, foto('12des-1735-pohon-kayak', .5, .7), "Sabtu, 12 Des · 17.35 WITA", "Golden hour", "di bawah ketapang",
    "Kayak dan pelampung sudah menunggu di pasir.", "top",
    note("Pilih<br>kayakmu", 880, 620), ARROW.format(d="M920 720 q20 90 -50 180")))
S.append(slide_foto(4, foto('07des-1747-ayunan-raksasa', .45, .55), "Senin, 7 Des · 17.47 WITA", "Berayun", "menghadap laut",
    "Ayunan raksasa, gratis untuk tamu.", "top",
    note("Kaki<br>menggantung", 700, 1060), ARROW.format(d="M690 1110 q-110 20 -220 60")))
S.append(slide_foto(5, foto('07des-1759-daun-kayak-merah-muda', .5, .5), "Senin, 7 Des · 17.59 WITA", "Mendayung dulu,", "sebelum gelap",
    "Langit merah muda, laut setenang kolam.", "top",
    note("Pelan<br>saja", 760, 720), ARROW.format(d="M790 810 q-30 60 -110 90")))
S.append(slide_foto(6, foto('07des-1800-tamu-memotret-matahari', .5, .8), "Senin, 7 Des · 18.00 WITA", "Semua ingin", "menyimpannya",
    "Jalur cahaya lurus sampai ke kaki.", "top",
    note("Satu foto<br>lagi", 660, 1000), ARROW.format(d="M650 1040 q-60 -10 -150 10")))
S.append(slide_foto(7, foto('09des-1802-matahari-tamu-berjalan', .5, .8), "Rabu, 9 Des · 18.02 WITA", "Jalan pelan", "ke bibir pantai",
    "Matahari sudah bulat, tinggal beberapa menit.", "top"))
S.append(slide_foto(8, foto('09des-1802-berdua-bawah-tirai', .5, .5), "Rabu, 9 Des · 18.02 WITA", "Berdua,", "menghadap laut",
    "Kursi kayu, tirai, dan matahari bulat.", "top"))
S.append(slide_foto(9, foto('09des-1803-empat-tamu-kayak-pasir', .35, .5), "Rabu, 9 Des · 18.03 WITA", "Teman jalan,", "teman senja",
    "Berdiri di bibir pantai, menunggu bersama."))
S.append(slide_foto(10, foto('09des-1803-tiga-kayak-matahari', .85, .5), "Rabu, 9 Des · 18.03 WITA", "Masih sempat", "mendayung",
    "Tiga kayak, satu cakrawala.", "top",
    note("Siapa paling<br>dekat?", 120, 860), ARROW.format(d="M200 960 q60 70 200 60")))
S.append(slide_foto(11, foto('11des-1805-tamu-resto-tirai', .5, .44), "Jumat, 11 Des · 18.05 WITA", "Matahari", "menyentuh laut",
    "Minuman dingin, kursi menghadap barat.", "top",
    note("Tepat<br>18.05", 64, 560), ARROW.format(d="M150 650 q90 60 270 20") + spark(486, 640, .8)))
S.append(slide_foto(12, foto('07des-1806-perahu-layar', .5, .5), "Senin, 7 Des · 18.06 WITA", "Perahu layar", "pulang pelan",
    "Satu layar terakhir sebelum langit gelap.", "top",
    note("Lihat<br>layarnya", 740, 760), ARROW.format(d="M760 850 q-60 60 -170 70")))
S.append(slide_foto(13, foto('07des-1807-kayak-oranye', .5, .6), "Senin, 7 Des · 18.07 WITA", "Kayak oranye,", "air keemasan",
    "Ada yang memilih tetap di laut.", "top"))
S.append(slide_foto(14, foto('09des-1820-dua-kayak', .47, .5), "Rabu, 9 Des · 18.20 WITA", "Beriringan", "pulang ke pantai",
    "Langit ungu, air tenang, dua kayak.", "top",
    note("Pelan saja,<br>pantai dekat", 600, 980), ARROW.format(d="M760 970 q40 -70 60 -150")))

# 15 CTA
S.append(f'''<div class="s" id="s15"><img class="bg" src="{foto('09des-1829-blue-hour-gazebo', .5, .32)}" alt="">
<div class="veil" style="background:linear-gradient(180deg,rgba(15,10,20,.5) 0%,rgba(15,10,20,.2) 40%,rgba(15,10,20,0) 55%)"></div>
<div class="txt sh" style="top:96px"><div class="kick">Rabu, 9 Des · 18.29 WITA</div>
<h1>Minggu ini,</h1><h2>giliranmu?</h2><p>Senja 14–20 Des sekitar 18.07–18.10 WITA.<br>Simpan dulu, lalu tag orang yang mau kamu ajak.</p></div>
{note("Lampu sudah<br>menyala", 760, 560)}
{svg(ARROW.format(d="M800 650 q0 50 -50 90"))}
<div class="bar">
 <div class="svc">
  <div><svg viewBox="0 0 40 40" fill="none" stroke="#A67C64" stroke-width="2" stroke-linejoin="round"><path d="M6 20 L20 6 L34 20 M10 17 V34 H30 V17 M17 34 V25 H23 V34"/></svg>Bungalow<br>Tepi Pantai</div><span class="sep"></span>
  <div><svg viewBox="0 0 40 40" fill="none" stroke="#A67C64" stroke-width="2" stroke-linecap="round"><path d="M12 6 V34 M8 6 V14 q0 4 4 4 q4 0 4 -4 V6 M28 34 V6 q-6 4 -6 14 h6"/></svg>Bajoy<br>Beach Resto</div><span class="sep"></span>
  <div><svg viewBox="0 0 40 40" fill="none" stroke="#A67C64" stroke-width="2" stroke-linecap="round"><path d="M3 26 q17 8 34 0 q-17 -5 -34 0z M8 10 L32 32 M6 8 l4 -1 l1 4z"/><circle cx="20" cy="15" r="3"/></svg>Sewa<br>Kayak</div><span class="sep"></span>
  <div><svg viewBox="0 0 40 40" fill="none" stroke="#A67C64" stroke-width="2" stroke-linecap="round"><path d="M8 24 a12 12 0 0 1 24 0 M4 24 H36 M10 30 H30 M15 35 H25 M20 6 v4 M9 11 l3 3 M31 11 l-3 3"/></svg>Senja<br>Dinner</div><span class="sep"></span>
  <div><svg viewBox="0 0 40 40" fill="none" stroke="#A67C64" stroke-width="2" stroke-linejoin="round"><path d="M5 26 V20 l4 -8 H31 l4 8 V26 Z M5 20 H35"/><circle cx="12" cy="28" r="3"/><circle cx="28" cy="28" r="3"/></svg>Antar-Jemput<br>Bandara</div>
 </div>
 <div class="cfoot"><div class="tag">Tempat senja pulang</div>
  <div class="cta"><div class="btn"><svg viewBox="0 0 32 32" fill="#5A3E31"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>WhatsApp</div>
  <div class="small">{WA}<br>Info &amp; reservasi</div></div></div>
</div></div>''')

assert len(S) == N
def tandai(html):
    """Tandai foto latar dengan file mentah + fokus, agar render_hq.py memakai resolusi penuh."""
    for src, (nama, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="mentah/2026-12-senja-minggu-lalu/{nama}.jpg" data-fx="{fx}" data-fy="{fy}"')
    return html
S = [tandai(x) for x in S]
CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print(N, "slide ->", H / "carousel.html")
