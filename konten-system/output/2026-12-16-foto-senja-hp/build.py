"""Carousel feed 8 slide "Cara Memotret Senja Pakai HP" (IDE-022, Tips & senja), 1080x1350.
Susunan sistem/formula-carousel.md: Hook → Problem → 5 trik (Value/Example) → CTA.
Fakta: data/fakta.md (30 menit sebelum terbenam, jam Desember, afterglow ±20 menit); jam foto dari KATALOG_FOTO.md.
Trik memotret = pengetahuan umum fotografi HP, tanpa klaim fasilitas. Ilustrasi sketsa: scripts/ilustrasi.py.
Jalankan dari konten-system/:
  python3 output/2026-12-16-foto-senja-hp/build.py
  python3 scripts/render_hq.py output/2026-12-16-foto-senja-hp/carousel.html output/2026-12-16-foto-senja-hp/ig --ukuran 1080x1350
"""
import sys, pathlib
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi  # ilustrasi sketsa pensil (scripts/ilustrasi.py)
KERTAS = ('<svg style="position:absolute;inset:0" width="1080" height="1350"><filter id="kt"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="2"/>'
          '<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .18  0 0 0 .22 0"/></filter><rect width="1080" height="1350" filter="url(#kt)"/></svg>')
PEACH = "background:#F3CDAA"

ED = H / "edit"; ED.mkdir(exist_ok=True)
A = ROOT / "assets/photos"
WA = "0821-8903-3044"
N = 8
REG = {}


def foto(path, w, h, fx=.5, fy=.5, jernih=.3):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), jernih), out, 92)
    return f"edit/{out.name}"


def latar(rel, fx=.5, fy=.5):
    """Foto penuh 1080x1350 dari file asli resolusi penuh (render_hq data-mentah)."""
    src = foto(KS / rel, 1080, 1350, fx, fy)
    REG[src] = (rel, fx, fy)
    return f'<img class="bg" src="{src}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover" alt="">'


def img(src, x, y, w, h, extra=""):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" alt="">'


def foot(i, gelap=False):
    c = ' style="color:#F4E6D2;border-color:rgba(251,244,236,.35)"' if gelap else ''
    return f'<div class="foot"{c}><span>SunaRi · Selayar</span><span>{i:02d} / {N}' + ('&nbsp;&nbsp;·&nbsp;&nbsp;Geser →' if i < N else '') + '</span></div>'



S = []

# 01 HOOK: siluet orang memotret senja dengan HP
S.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/34-pasangan-selfie-bawah-daun.jpg", .5, .24)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.55) 0%,rgba(40,25,15,.25) 26%,rgba(40,25,15,0) 42%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:110px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Tips foto senja</div>
 <div class="judul" style="color:#FBF4EC;font-size:76px;margin-top:16px">Senjanya indah,<br>di foto kok <i style="color:#FDB15D">biasa saja?</i></div>
 <div class="isi" style="color:#FBF4EC;font-size:36px;margin-top:20px">5 trik sederhana, cukup pakai HP</div></div>
{foot(1, True)}</div>""")

# 02 PROBLEM: ilustrasi memotret, layar pucat
masalah = ["Langit jadi putih pucat", "Matahari cuma titik terang", "Warnanya tidak seperti aslinya"]
lm = "".join(f'<div class="li" style="padding:18px 0;border-color:rgba(90,62,49,.22)"><div class="dot"></div><div class="isi" style="font-size:35px">{m}</div></div>' for m in masalah)
S.append(f"""<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:64px;right:64px;top:100px">
 <div class="kicker">Pernah begini?</div>
 <div class="judul" style="margin-top:16px;font-size:72px">Di mata indah,<br><i>di layar pucat</i></div>
 <div style="margin-top:24px">{lm}</div></div>
<div style="position:absolute;left:150px;top:690px">{ilustrasi.memotret_senja(780)}</div>
{foot(2)}</div>""")


def trik(i, no, judul, isi, panel):
    return f"""<div class="s">
{panel}
<div style="position:absolute;left:64px;top:740px"><span class="badge">{no}</span></div>
<div style="position:absolute;left:64px;right:64px;top:850px">
 <div class="kicker">Trik #{no}</div>
 <div class="judul" style="margin-top:14px;font-size:60px">{judul}</div>
 <div class="isi" style="margin-top:22px;font-size:34px">{isi}</div></div>
{foot(i)}</div>"""


def label(t):
    return f'<div style="position:absolute;right:40px;top:40px;background:rgba(40,25,15,.6);color:#FBF4EC;font-weight:600;font-size:24px;letter-spacing:.06em;padding:10px 20px;border-radius:999px">{t}</div>'


S.append(trik(3, 1, "Datang <i>lebih awal</i>",
              "Tiba 30 menit sebelum terbenam. Desember: sekitar 18.00–18.15.",
              img(foto(A / "senja/39-kayak-single-samping-1753.jpg", 1080, 780, .5, .55), 0, 0, 1080, 780) + label("Pukul 17.53")))
S.append(trik(4, 2, "Ketuk langit, <i>turunkan terang</i>",
              "Ketuk dekat matahari, lalu geser ikon matahari ke bawah. Warna lebih pekat.",
              f'<div style="position:absolute;left:0;top:0;width:1080px;height:780px;overflow:hidden;{PEACH}">{KERTAS}'
              f'<div style="position:absolute;left:270px;top:40px">{ilustrasi.layar_hp_eksposur(540)}</div></div>'))
S.append(trik(5, 3, "Biarkan <i>jadi siluet</i>",
              "Taruh orang, kayak, atau pohon di depan matahari. Biarkan gelap.",
              img(foto(A / "senja/40-kayak-single-belakang-a-1753.jpg", 1080, 780, .5, .62), 0, 0, 1080, 780)))
grid = ('<svg style="position:absolute;left:0;top:0" width="1080" height="780">'
        + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="780" stroke="#fff" stroke-width="2" opacity=".75"/>' for x in (360, 720))
        + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#fff" stroke-width="2" opacity=".75"/>' for y in (260, 520))
        + '</svg>')
S.append(trik(6, 4, "Nyalakan <i>garis bantu</i>",
              "Cakrawala di garis bawah dan lurus. Langitnya jadi lebih luas.",
              img(foto(A / "senja/66-matahari-setengah-kayak-1754.jpg", 1080, 780, .5, .934), 0, 0, 1080, 780) + grid))
S.append(trik(7, 5, "Jangan <i>langsung pulang</i>",
              "Langit sering memerah lagi sekitar 20 menit setelah matahari hilang.",
              img(foto(A / "senja/37-afterglow-kayak-pelampung-1814.jpg", 1080, 780, .5, .5), 0, 0, 1080, 780) + label("Pukul 18.14")))

# 08 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
S.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/44-dua-kayak-emas-1743.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.15) 0%,rgba(40,25,15,0) 30%,rgba(40,25,15,.5) 48%,rgba(40,25,15,.82) 66%,rgba(40,25,15,.93) 100%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:700px;text-align:center">
 <div class="judul" style="color:#FBF4EC;font-size:62px">Simpan dulu, praktikkan</div>
 <div class="judul" style="color:#FDB15D;font-size:70px;font-style:italic">di senja berikutnya.</div></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:930px;text-align:center;color:#FBF4EC">
 <div style="margin:0 auto 26px;width:240px;height:1.5px;background:#FDB15D"></div>
 <div class="isi">Simpan untuk liburanmu · Tag orang yang mau kamu ajak</div>
 <div style="margin-top:28px"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:220px;height:auto;margin-top:30px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar"></div>
</div>""")

assert len(S) == N


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + tandai("".join(S)) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
