"""Carousel feed 9 slide "5 Kesalahan Pertama Kali ke Selayar" (IDE-018, Tips trip), 1080x1350. Tanpa poin kima (permintaan pemilik).
Susunan sistem/formula-carousel.md: Hook → Problem → 5 kesalahan (Value/Example) → Ending ringkasan → CTA.
Fakta: data/fakta.md (jemputan H-1, 30 menit sebelum senja, afterglow ±20 menit, panduan air surut, kapal malam tidak tiap hari).
Jalankan dari konten-system/:
  python3 output/2026-12-15-5-kesalahan-selayar/build.py
  python3 scripts/render_hq.py output/2026-12-15-5-kesalahan-selayar/carousel.html output/2026-12-15-5-kesalahan-selayar/ig --ukuran 1080x1350
"""
import sys, pathlib
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna
sys.path.insert(0, str(H))
import ilustrasi

KERTAS = ('<svg style="position:absolute;inset:0" width="1080" height="1350"><filter id="kt"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="2"/>'
          '<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .18  0 0 0 .22 0"/></filter><rect width="1080" height="1350" filter="url(#kt)"/></svg>')
PEACH = "background:#F3CDAA"

ED = H / "edit"; ED.mkdir(exist_ok=True)
A = ROOT / "assets/photos"
WA = "0821-8903-3044"
N = 9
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
SH = 'class="sh"'

# 01 HOOK
S.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/74-matahari-menyentuh-laut-kapal.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,0) 30%,rgba(40,25,15,.55) 55%,rgba(40,25,15,.9) 85%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:860px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Pertama kali ke Selayar?</div>
 <div class="judul" style="color:#FBF4EC;font-size:76px;margin-top:16px">Jangan berangkat<br>sebelum tahu</div>
 <div class="judul" style="color:#FDB15D;font-size:104px;font-style:italic;margin-top:4px">5 hal ini</div></div>
{foot(1, True)}</div>""")

# 02 PROBLEM (kertas peach + ilustrasi sketsa)
masalah = ["Lama menunggu di bandara", "Senja terlewat beberapa menit", "Kaki tergores saat air surut"]
lm = "".join(f'<div class="li" style="padding:22px 0;border-color:rgba(90,62,49,.22)"><div class="dot"></div><div class="isi" style="font-size:36px">{m}</div></div>' for m in masalah)
S.append(f"""<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:64px;right:64px;top:110px">
 <div class="kicker">Sering terjadi</div>
 <div class="judul" style="margin-top:18px;font-size:74px">Liburan pertama<br><i>terganjal hal kecil</i></div>
 <div style="margin-top:30px">{lm}</div></div>
<div style="position:absolute;left:64px;top:735px">{ilustrasi.senja_terlewat()}</div>
<div class="judul" style="position:absolute;left:64px;right:64px;top:1180px;font-size:46px;text-align:center"><i style="color:var(--deep)">Semuanya bisa dihindari.</i></div>
{foot(2)}</div>""")


def salah(i, no, judul, solusi, src):
    return f"""<div class="s">
{img(src, 0, 0, 1080, 780)}
<div style="position:absolute;left:64px;top:740px"><span class="badge">{no}</span></div>
<div style="position:absolute;left:64px;right:64px;top:850px">
 <div class="kicker">Kesalahan #{no}</div>
 <div class="judul" style="margin-top:14px;font-size:60px">{judul}</div>
 <div class="isi" style="margin-top:24px;font-size:34px"><b style="color:var(--hl)">Lebih baik:</b> {solusi}</div></div>
{foot(i)}</div>"""


def peta(nama, f):
    out = ED / nama
    if not out.exists():
        Image.open(ROOT / "assets/maps" / f).convert("RGB").crop((0, 580, 1080, 1360)).save(out)
    return "edit/" + nama


# foto air surut: bagian bawah slide 15 seri air surut 12 Des (tanpa teks, tamu dari belakang)
surut = ED / "air-surut-jalan-1080x780.jpg"
if not surut.exists():
    Image.open(KS / "output/2026-12-12-air-surut/ig/15.jpg").convert("RGB").crop((0, 500, 1080, 1280)).save(surut, quality=95)

S.append(salah(3, 1, "Mendarat dulu,<br><i>baru cari jemputan</i>",
               "kirim jadwal pesawat atau kapal, pesan jemputan paling lambat H-1.",
               peta("peta-pesawat.png", "04_rute1_pesawat.png")))
S.append(salah(4, 2, "Turun ke pantai<br><i>mepet jam senja</i>",
               "datang 30 menit sebelumnya. Desember: terbenam sekitar 18.00–18.15.",
               foto(A / "senja/35-matahari-cakrawala-1751.jpg", 1080, 780, .5, .52)))
S.append(salah(5, 3, "Pulang begitu<br><i>matahari hilang</i>",
               "tunggu sebentar. Langit sering memerah lagi sekitar 20 menit.",
               foto(KS / "mentah/2026-12-senja-minggu-lalu/07des-1807-afterglow-langit.jpg", 1080, 780, .5, .5)))
S.append(salah(6, 4, "Turun ke air surut<br><i>tanpa persiapan</i>",
               "pakai sepatu karang, jangan injak bulu babi, kembali sebelum air naik.",
               "edit/" + surut.name))
S.append(salah(7, 5, "Mengira kapal langsung<br><i>berangkat tiap hari</i>",
               "feri penyeberangan ada tiap hari, tapi kapal langsung Makassar–Benteng tidak.",
               peta("peta-kapal.png", "06_rute3_kapal_laut.png")))

# 08 ENDING ringkasan
ok = ["Pesan jemputan H-1", "Di pantai 30 menit sebelum senja", "Tunggu langit memerah lagi",
      "Sepatu karang saat air surut", "Cek jadwal kapal langsung"]
lo = "".join(f'<div class="li" style="padding:15px 0;border-color:rgba(90,62,49,.22)"><div style="flex:none;width:48px;height:48px;border-radius:50%;background:var(--coral);color:#fff;font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center">✓</div><div class="isi" style="font-size:34px">{t}</div></div>' for t in ok)
S.append(f"""<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:64px;right:64px;top:100px">
 <div class="kicker">Ringkasnya</div>
 <div class="judul" style="margin-top:16px;font-size:68px">Lima hal kecil,<br><i>liburan lebih tenang</i></div>
 <div style="margin-top:26px">{lo}</div></div>
<div style="position:absolute;left:64px;top:780px">{ilustrasi.tenang_di_pantai()}</div>
{foot(8)}</div>""")

# 09 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
S.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/32-payung-lampu-senja-1751.jpg", .5, .45)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.15) 0%,rgba(40,25,15,0) 30%,rgba(40,25,15,.55) 50%,rgba(40,25,15,.85) 68%,rgba(40,25,15,.93) 100%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:720px;text-align:center">
 <div class="judul" style="color:#FBF4EC;font-size:64px">Datang siap,</div>
 <div class="judul" style="color:#FDB15D;font-size:72px;font-style:italic">tinggal menikmati senja.</div></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:940px;text-align:center;color:#FBF4EC">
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
