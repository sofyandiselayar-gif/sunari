"""Carousel feed 8 slide "Hari Pertama di Selayar" (IDE-017, Tips trip), 1080x1350.
Susunan mengikuti sistem/formula-carousel.md: Hook → Problem → Gambaran hari → 4 langkah (Value/Example) → Ending + CTA.
Fakta: data/fakta.md (pesawat tiba pagi, titip barang, land tour, check-in 14.00, jemputan bandara bisa diatur, jam senja).
Jalankan dari konten-system/:
  python3 output/2026-12-15-hari-pertama-selayar/build.py
  python3 scripts/render_hq.py output/2026-12-15-hari-pertama-selayar/carousel.html output/2026-12-15-hari-pertama-selayar/ig --ukuran 1080x1350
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

# 01 HOOK
S.append(f'''<div class="s" style="background:transparent">{latar("../assets/photos/taman/03-taman-dari-teras-bungalow.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,0) 30%,rgba(40,25,15,.55) 58%,rgba(40,25,15,.88) 85%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:700px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Hari pertama di Selayar</div>
 <div class="judul" style="color:#FBF4EC;font-size:70px;margin-top:16px">Pesawat mendarat pagi.<br>Kamar belum siap.</div>
 <div class="judul" style="color:#FDB15D;font-size:110px;font-style:italic;margin-top:6px">Lalu?</div></div>
{foot(1, True)}</div>''')

# 02 PROBLEM (kertas peach + ilustrasi sketsa: menunggu check-in di atas koper)
masalah = ["Menunggu check-in sambil menjaga koper", "Lelah, tapi belum bisa istirahat", "Kesorean, senja pertama terlewat"]
lm = "".join(f'<div class="li" style="padding:20px 0;border-color:rgba(90,62,49,.22)"><div class="dot"></div><div class="isi" style="font-size:35px">{m}</div></div>' for m in masalah)
S.append(f"""<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:64px;right:64px;top:100px">
 <div class="kicker">Pernah begini?</div>
 <div class="judul" style="margin-top:16px;font-size:72px">Hari pertama habis<br><i>untuk menunggu</i></div>
 <div style="margin-top:26px">{lm}</div></div>
<div style="position:absolute;left:130px;top:650px">{ilustrasi.menunggu_checkin(820)}</div>
<div class="judul" style="position:absolute;left:64px;right:64px;top:1186px;font-size:44px;text-align:center"><i style="color:var(--deep)">Padahal bisa jauh lebih seru.</i></div>
{foot(2)}</div>""")

# 03 GAMBARAN HARI
alur = [("Pagi", "Mendarat di Selayar"), ("", "Titip koper di resort"), ("", "Land tour, jelajah darat"),
        ("14.00", "Kembali, check-in &amp; istirahat"), ("Sore", "Senja pertama di tepi pantai")]
la = "".join(f'''<div style="display:flex;gap:34px;align-items:center;position:relative;padding:34px 0">
 <div style="flex:none;width:130px;text-align:right;font-family:Playfair;font-size:40px;color:var(--hl)">{j}</div>
 <div style="flex:none;width:26px;height:26px;border-radius:50%;background:{'var(--coral)' if k in (0, 4) else 'var(--krem)'};border:4px solid var(--coral);z-index:1"></div>
 <div class="isi" style="font-size:34px">{t}</div></div>''' for k, (j, t) in enumerate(alur))
S.append(f'''<div class="s">
<div style="position:absolute;left:64px;right:64px;top:130px">
 <div class="kicker">Begini harimu</div>
 <div class="judul" style="margin-top:18px">Dari bandara<br><i>sampai senja</i></div></div>
<div style="position:absolute;left:241px;top:528px;width:4px;height:468px;background:rgba(255,138,92,.45)"></div>
<div style="position:absolute;left:64px;right:64px;top:470px">{la}</div>
{foot(3)}</div>''')


# 04–07 LANGKAH
def langkah(i, no, waktu, judul, isi, src):
    return f'''<div class="s">
{img(src, 0, 0, 1080, 780)}
<div style="position:absolute;left:64px;top:740px"><span class="badge">{no}</span></div>
<div style="position:absolute;left:64px;right:64px;top:850px">
 <div class="kicker">{waktu}</div>
 <div class="judul" style="margin-top:14px;font-size:62px">{judul}</div>
 <div class="isi" style="margin-top:22px;font-size:34px">{isi}</div></div>
{foot(i)}</div>'''


# peta: potong 1:1 dari peta 1080x1920 (tanpa perbesar)
peta = ED / "peta-selayar-bandara.png"
if not peta.exists():
    Image.open(ROOT / "assets/maps/07_pulau_selayar.png").convert("RGB").crop((0, 400, 1080, 1180)).save(peta)
S.append(langkah(4, 1, "Pagi · Bandara H. Aroeppala", "Mendarat pagi,<br><i>langsung dijemput</i>",
                 "Kirim jadwal pesawatmu sehari sebelumnya, jemputan ke resort bisa kami atur.", "edit/" + peta.name))
S.append(langkah(5, 2, "Tiba di resort", "Kamar belum siap?<br><i>Titip koper dulu</i>",
                 "Barangmu aman di resort. Kamu bisa langsung jalan dengan ringan.",
                 foto(A / "superior-bungalow/02-eksterior-depan.jpg", 1080, 780, .5, .55)))
S.append(langkah(6, 3, "Siang", "Lanjut land tour,<br><i>jelajah Selayar</i>",
                 "Rute dan lamanya bisa diatur bersama kami lewat WhatsApp.",
                 foto(A / "pantai/03-pulau-di-seberang.jpg", 1080, 780, .5, .62)))
S.append(langkah(7, 4, "14.00 check-in · sore ke pantai", "Istirahat, lalu<br><i>senja pertamamu</i>",
                 "Turun ke pantai 30 menit sebelum senja. Desember: sekitar 18.00–18.15.",
                 foto(A / "senja/57-matahari-cakrawala-emas-1753.jpg", 1080, 780, .5, .52)))

# 08 ENDING + CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
S.append(f'''<div class="s" style="background:transparent">{latar("../assets/photos/senja/29-dua-kursi-menghadap-senja.jpg", .5, .45)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.2) 0%,rgba(40,25,15,0) 30%,rgba(40,25,15,.5) 48%,rgba(40,25,15,.8) 68%,rgba(40,25,15,.92) 100%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:700px;text-align:center">
 <div class="judul" style="color:#FBF4EC;font-size:64px">Hari pertama yang ringan,</div>
 <div class="judul" style="color:#FDB15D;font-size:72px;font-style:italic">ditutup senja.</div></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:920px;text-align:center;color:#FBF4EC">
 <div style="margin:0 auto 26px;width:240px;height:1.5px;background:#FDB15D"></div>
 <div class="isi">Simpan untuk liburanmu · Tag orang yang mau kamu ajak</div>
 <div style="margin-top:28px"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:220px;height:auto;margin-top:34px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar"></div>
</div>''')

assert len(S) == N


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + tandai("".join(S)) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
