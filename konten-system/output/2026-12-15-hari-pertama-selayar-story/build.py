"""Story 6 frame "Hari Pertama di Selayar" (IDE-017), 1080x1920, pendamping carousel output/2026-12-15-hari-pertama-selayar.
Nomor WhatsApp di setiap frame (aturan 18). Teks di zona aman (y ≥ 270, bawah ±250 px kosong untuk stiker).
Jalankan dari konten-system/:
  python3 output/2026-12-15-hari-pertama-selayar-story/build.py
  python3 scripts/render_hq.py output/2026-12-15-hari-pertama-selayar-story/story.html output/2026-12-15-hari-pertama-selayar-story/ig --ukuran 1080x1920
"""
import sys, pathlib
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi  # ilustrasi sketsa pensil (scripts/ilustrasi.py)
KERTAS = ('<svg style="position:absolute;inset:0" width="1080" height="1920"><filter id="kt"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="2"/>'
          '<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .18  0 0 0 .22 0"/></filter><rect width="1080" height="1920" filter="url(#kt)"/></svg>')
PEACH = "background:#F3CDAA"

ED = H / "edit"; ED.mkdir(exist_ok=True)
A = ROOT / "assets/photos"
WA = "0821-8903-3044"
REG = {}


def foto(path, w, h, fx=.5, fy=.5, jernih=.3):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), jernih), out, 92)
    return f"edit/{out.name}"


def latar(rel, fx=.5, fy=.5):
    src = foto(KS / rel, 1080, 1920, fx, fy)
    REG[src] = (rel, fx, fy)
    return f'<img class="bg" src="{src}" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">'


def img(src, x, y, w, h, extra=""):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" alt="">'


WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'


def wa(top, teks=None):
    """Nomor WhatsApp wajib di setiap frame story (aturan 18)."""
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span class="wa">{WA_SVG}{teks or "WhatsApp " + WA}</span></div>'


F = []

# 1 HOOK
F.append(f'''<div class="s" style="background:transparent">{latar("../assets/photos/taman/03-taman-dari-teras-bungalow.jpg", .45, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.35) 0%,rgba(40,25,15,0) 18%,rgba(40,25,15,.1) 40%,rgba(40,25,15,.75) 62%,rgba(40,25,15,.9) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:1000px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Hari pertama di Selayar</div>
 <div class="judul" style="color:#FBF4EC;font-size:78px;margin-top:18px">Pesawat mendarat pagi.<br>Kamar belum siap.</div>
 <div class="judul" style="color:#FDB15D;font-size:120px;font-style:italic;margin-top:4px">Lalu?</div></div>
{wa(1590)}
</div>''')

# 2 PROBLEM + POLLING (kertas peach + ilustrasi; polling di ruang y ±720–960)
F.append(f'''<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:290px">
 <div class="kicker">Jujur saja</div>
 <div class="judul" style="margin-top:20px;font-size:84px">Hari pertamamu<br><i>biasanya…</i></div>
 <div class="isi" style="margin-top:32px;font-size:38px;color:var(--drift)">Menunggu check-in sambil menjaga koper, atau langsung jalan-jalan?</div></div>
<div style="position:absolute;left:110px;top:990px">{ilustrasi.menunggu_checkin(860)}</div>
{wa(1560)}
</div>''')

# 3 GARIS WAKTU
alur = [("Pagi", "Mendarat di Selayar"), ("", "Titip koper di resort"), ("", "Land tour, jelajah darat"),
        ("14.00", "Check-in &amp; istirahat"), ("Sore", "Senja pertama di tepi pantai")]
la = "".join(f'''<div style="display:flex;gap:34px;align-items:center;padding:40px 0">
 <div style="flex:none;width:140px;text-align:right;font-family:Playfair;font-size:44px;color:var(--hl)">{j}</div>
 <div style="flex:none;width:30px;height:30px;border-radius:50%;background:{'var(--coral)' if k in (0, 4) else 'var(--krem)'};border:4px solid var(--coral);z-index:1"></div>
 <div class="isi" style="font-size:38px">{t}</div></div>''' for k, (j, t) in enumerate(alur))
F.append(f'''<div class="s">
<div style="position:absolute;left:72px;right:72px;top:290px">
 <div class="kicker">Begini harimu</div>
 <div class="judul" style="margin-top:18px;font-size:80px">Dari bandara<br><i>sampai senja</i></div></div>
<div style="position:absolute;left:259px;top:722px;width:4px;height:560px;background:rgba(255,138,92,.45)"></div>
<div style="position:absolute;left:72px;right:72px;top:650px">{la}</div>
{wa(1480)}
</div>''')

# 4 LANGKAH 1–2
peta = ED / "peta-selayar-story.png"
if not peta.exists():
    Image.open(ROOT / "assets/maps/07_pulau_selayar.png").convert("RGB").crop((0, 380, 1080, 1160)).save(peta)
F.append(f'''<div class="s">
{img("edit/" + peta.name, 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div style="display:flex;gap:26px;align-items:flex-start"><span class="badge">1</span><div>
  <div class="judul" style="font-size:56px">Mendarat pagi, <i>dijemput</i></div>
  <div class="isi" style="font-size:34px;margin-top:10px">Kirim jadwal pesawatmu H-1, jemputan bisa kami atur.</div></div></div>
 <div style="display:flex;gap:26px;align-items:flex-start;margin-top:56px"><span class="badge">2</span><div>
  <div class="judul" style="font-size:56px">Kamar belum siap? <i>Titip koper</i></div>
  <div class="isi" style="font-size:34px;margin-top:10px">Barangmu aman di resort, kamu jalan dengan ringan.</div></div></div></div>
{wa(1560)}
</div>''')

# 5 LANGKAH 3–4
F.append(f'''<div class="s">
{img(foto(A / "senja/57-matahari-cakrawala-emas-1753.jpg", 1080, 780, .5, .5), 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div style="display:flex;gap:26px;align-items:flex-start"><span class="badge">3</span><div>
  <div class="judul" style="font-size:56px">Lanjut <i>land tour</i></div>
  <div class="isi" style="font-size:34px;margin-top:10px">Rute dan lamanya bisa diatur bersama kami.</div></div></div>
 <div style="display:flex;gap:26px;align-items:flex-start;margin-top:56px"><span class="badge">4</span><div>
  <div class="judul" style="font-size:56px">14.00 check-in, <i>lalu senja</i></div>
  <div class="isi" style="font-size:34px;margin-top:10px">Turun ke pantai 30 menit sebelumnya. Desember: ±18.00–18.15.</div></div></div></div>
{wa(1560)}
</div>''')

# 6 CTA
F.append(f'''<div class="s" style="background:transparent">{latar("../assets/photos/senja/29-dua-kursi-menghadap-senja.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.25) 0%,rgba(40,25,15,0) 25%,rgba(40,25,15,.45) 45%,rgba(40,25,15,.8) 62%,rgba(40,25,15,.92) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:960px;text-align:center;color:#FBF4EC">
 <div class="judul" style="color:#FBF4EC;font-size:70px">Mau dibantu atur<br>hari pertamamu?</div>
 <div class="isi" style="margin-top:26px;font-size:36px">Jemputan, titip koper, land tour, sampai senja.</div></div>
{wa(1400)}
<div class="sh" style="position:absolute;left:0;right:0;top:1510px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:240px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar"></div>
</div>''')


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (KS / "output/2026-12-15-hari-pertama-selayar/gaya.css").read_text() + "\n.s{height:1920px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + tandai("".join(F)) + '</body></html>')
print(len(F), "frame ->", H / "story.html")
