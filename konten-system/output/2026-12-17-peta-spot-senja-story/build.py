"""Story 7 frame "Peta Spot Foto Senja di SunaRi" (IDE-027), 1080x1920, pendamping carousel output/2026-12-17-peta-spot-senja.
Denah tinta kuas skematis (scripts/ilustrasi.peta_spot, bukan skala). Foto asli Desember, jam dari EXIF.
WhatsApp di setiap frame (aturan 18). Teks di zona aman (y ≥ 270; ±250 px bawah kosong).
Jalankan dari konten-system/:
  python3 output/2026-12-17-peta-spot-senja-story/build.py
  python3 scripts/render_hq.py output/2026-12-17-peta-spot-senja-story/story.html output/2026-12-17-peta-spot-senja-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
C = KS / "output/2026-12-17-peta-spot-senja"
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi

ED = H / "edit"; ED.mkdir(exist_ok=True)
KERTAS = ilustrasi.kertas(1080, 1920)
PAPER = ilustrasi.LATAR
M = "mentah/2026-12-senja-minggu-lalu/"
WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'


def latar(rel, fx=.5, fy=.5):
    src = ED / (pathlib.Path(rel).stem + "-1080x1920.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 3840), (fx, fy)), .3), src, 92)
    return (f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" '
            'style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">')


def foto(rel, w, h, fx=.5, fy=.5):
    p = KS / rel
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


def wa(top):
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>'


def bulat(n, d=56, fs=32):
    return (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{d}px;height:{d}px;border-radius:50%;'
            f'background:#FF8A5C;color:#fff;font-family:Playfair;font-size:{fs}px;flex:none;text-shadow:none">{n}</span>')


SPOT = [
    (1, "Pohon &amp; kayak", M + "12des-1735-pohon-kayak.jpg", .5, .6, "17.35"),
    (2, "Ayunan raksasa", M + "07des-1747-ayunan-raksasa.jpg", .5, .5, "17.47"),
    (3, "Bawah ketapang", M + "06des-1754-kayak-bawah-daun.jpg", .5, .5, "17.54"),
    (4, "Meja bertirai", M + "09des-1802-berdua-bawah-tirai.jpg", .55, .55, "18.02"),
    (5, "Daun kelapa", M + "09des-1803-daun-kelapa-matahari.jpg", .62, .5, "18.03"),
    (6, "Gazebo berlampu", M + "09des-1829-blue-hour-gazebo.jpg", .5, .62, "18.29"),
]
F = []

# 1 HOOK
F.append(f"""<div class="s" style="background:transparent">{latar(M + "09des-1802-matahari-besar.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.66) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D;font-size:26px">Peta spot foto senja</div>
 <div class="judul" style="color:#FBF4EC;font-size:88px;margin-top:20px">Mau foto senja<br>di <i style="color:#FDB15D">SunaRi?</i></div>
 <div class="isi" style="color:#FBF4EC;font-size:40px;margin-top:22px">Simpan 6 titik ini dulu.</div></div>
{wa(1540)}</div>""")

# 2 PETA
k = 1000 / ilustrasi.PETA_VB[0]
PX, PY = 40, 520
pin = "".join(f'<div style="position:absolute;left:{PX + x * k - 30:.0f}px;top:{PY + y * k - 30:.0f}px">{bulat(n, 60, 34)}</div>'
              for n, (x, y) in enumerate(ilustrasi.PETA_TITIK, 1))
leg = "".join(f'<div style="display:flex;align-items:center;gap:16px;height:66px">{bulat(n, 46, 27)}'
              f'<span class="isi" style="font-size:32px">{nama}</span>'
              f'<span style="margin-left:auto;font-weight:600;font-size:30px;color:#C0592C">{jam}</span></div>'
              for n, nama, _, _, _, jam in SPOT)
F.append(f"""<div class="s" style="{PAPER}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:290px">
 <div class="kicker" style="font-size:26px">Peta spot foto senja</div>
 <div class="judul" style="margin-top:16px;font-size:80px">Satu sore,<br><i>enam titik</i></div></div>
<div style="position:absolute;left:{PX}px;top:{PY}px">{ilustrasi.peta_spot(1000)}</div>{pin}
<div style="position:absolute;right:72px;top:{PY + 500}px;font-size:22px;font-weight:600;letter-spacing:.08em;color:#A67C64">Ilustrasi, bukan skala</div>
<div style="position:absolute;left:72px;right:72px;top:{PY + 548}px;display:grid;grid-template-columns:1fr 1fr;column-gap:44px">{leg}</div>
{wa(1330)}</div>""")


# 3–5 DUA SPOT PER FRAME
def dua(a, b, kicker):
    kol = ""
    for i, (n, nama, f, fx, fy, jam) in enumerate((a, b)):
        x = 24 + i * 528
        kol += (f'<img class="ph" src="{foto(f, 504, 860, fx, fy)}" style="left:{x}px;top:420px;width:504px;height:860px;border-radius:18px" alt="">'
                f'<div style="position:absolute;left:{x}px;width:504px;top:1300px;display:flex;align-items:center;gap:16px">{bulat(n, 56, 32)}'
                f'<div><div class="judul" style="font-size:40px">{nama}</div>'
                f'<div style="font-weight:600;font-size:30px;color:#C0592C;margin-top:4px">pukul {jam}</div></div></div>')
    return f"""<div class="s" style="{PAPER}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:290px"><div class="kicker" style="font-size:26px">{kicker}</div></div>
{kol}
{wa(1480)}</div>"""


F.append(dua(SPOT[0], SPOT[1], "Spot 1 &amp; 2 · golden hour"))
F.append(dua(SPOT[2], SPOT[3], "Spot 3 &amp; 4 · matahari turun"))
F.append(dua(SPOT[4], SPOT[5], "Spot 5 &amp; 6 · menyentuh laut, lalu lampu"))

# 6 POLLING (ruang stiker di pasir, y ±1220–1470; jangan menutupi tamu di ayunan)
F.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/aktivitas/07-ayunan-gaun-merah-tengah.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.72) 0%,rgba(30,18,10,.45) 30%,rgba(30,18,10,0) 44%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D;font-size:26px">Jawab dulu</div>
 <div class="judul" style="color:#FBF4EC;font-size:80px;margin-top:18px">Kamu mau foto<br><i style="color:#FDB15D">di titik mana?</i></div></div>
{wa(1540)}</div>""")

# 7 CTA
F.append(f"""<div class="s" style="background:transparent">{latar(M + "09des-1815-kayak-emas.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.66) 0%,rgba(30,18,10,.4) 30%,rgba(30,18,10,0) 46%,rgba(30,18,10,0) 64%,rgba(30,18,10,.7) 78%,rgba(30,18,10,.85) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;text-align:center;color:#FBF4EC">
 <div class="judul" style="color:#FBF4EC;font-size:72px">Satu sore, enam titik.</div>
 <div class="judul" style="color:#FDB15D;font-size:76px;font-style:italic;margin-top:6px">Senjanya menunggumu.</div>
 <div class="isi" style="font-size:36px;margin-top:26px">Simpan untuk liburanmu.<br>Tag orang yang mau kamu ajak.</div></div>
{wa(790)}
<div style="position:absolute;left:0;right:0;top:900px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:240px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.7))" alt="SunaRi Beach Resort Selayar"></div>
</div>""")

CSS = (C / "gaya.css").read_text() + "\n.s{height:1920px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + "".join(F) + '</body></html>')
print(len(F), "frame ->", H / "story.html")
