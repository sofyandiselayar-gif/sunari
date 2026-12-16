"""Story 6 frame "Cara Memotret Senja Pakai HP" (IDE-022), 1080x1920, pendamping carousel output/2026-12-16-foto-senja-hp.
Ilustrasi sketsa pensil (scripts/ilustrasi.py). WhatsApp di setiap frame (aturan 18). Teks di zona aman (y ≥ 270; ±250 px bawah kosong).
Jalankan dari konten-system/:
  python3 output/2026-12-16-foto-senja-hp-story/build.py
  python3 scripts/render_hq.py output/2026-12-16-foto-senja-hp-story/story.html output/2026-12-16-foto-senja-hp-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
C = KS / "output/2026-12-16-foto-senja-hp"
sys.path.insert(0, str(KS / "scripts"))
import ilustrasi, warna
ROOT = KS.parent
ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}


def latar(rel, fx=.5, fy=.5):
    src = ED / (pathlib.Path(rel).stem + "-1080x1920.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 3840), (fx, fy)), .3), src, 92)
    REG["edit/" + src.name] = (rel, fx, fy)
    return f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">'

WA = "0821-8903-3044"
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
KERTAS = ('<svg style="position:absolute;inset:0" width="1080" height="1920"><filter id="kt"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="2"/>'
          '<feColorMatrix values="0 0 0 0 .35  0 0 0 0 .25  0 0 0 0 .18  0 0 0 .22 0"/></filter><rect width="1080" height="1920" filter="url(#kt)"/></svg>')
PEACH = "background:#F3CDAA"


def wa(top):
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>'


def img(src, x, y, w, h):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" alt="">'


def poin(no, judul, isi, atas=0):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;margin-top:{atas}px"><span class="badge">{no}</span><div>
  <div class="judul" style="font-size:54px">{judul}</div>
  <div class="isi" style="font-size:34px;margin-top:10px">{isi}</div></div></div>'''


A = ROOT / "assets/photos"


def foto(rel, w, h, fx=.5, fy=.5):
    p = KS / rel
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


def label(t):
    return f'<div style="position:absolute;right:40px;top:40px;background:rgba(40,25,15,.6);color:#FBF4EC;font-weight:600;font-size:26px;letter-spacing:.06em;padding:10px 22px;border-radius:999px">{t}</div>'


F = []

# 1 HOOK
F.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/66-matahari-setengah-kayak-1754.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.6) 0%,rgba(40,25,15,.3) 30%,rgba(40,25,15,0) 45%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:290px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Tips foto senja</div>
 <div class="judul" style="color:#FBF4EC;font-size:84px;margin-top:18px">Senjanya indah,<br>di foto kok <i style="color:#FDB15D">biasa saja?</i></div>
 <div class="isi" style="color:#FBF4EC;font-size:38px;margin-top:22px">5 trik sederhana, cukup pakai HP</div></div>
{wa(760)}</div>""")

# 2 MASALAH + POLLING (ruang stiker y ±700–980)
F.append(f"""<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:300px">
 <div class="kicker">Jujur saja</div>
 <div class="judul" style="margin-top:20px;font-size:84px">Foto senjamu<br><i>biasanya…</i></div></div>
<div style="position:absolute;left:110px;top:1000px">{ilustrasi.memotret_senja(860)}</div>
{wa(1560)}</div>""")

# 3 TRIK 1–2
F.append(f"""<div class="s">
<div style="position:absolute;left:0;top:0;width:1080px;height:780px;overflow:hidden;{PEACH}">{KERTAS}
 <div style="position:absolute;left:285px;top:50px">{ilustrasi.layar_hp_eksposur(510)}</div></div>
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Trik 1 &amp; 2</div>
 {poin(1, "Datang <i>lebih awal</i>", "30 menit sebelum terbenam. Desember: ±18.00–18.15.")}
 {poin(2, "Ketuk langit, <i>turunkan terang</i>", "Ketuk dekat matahari, geser ikon matahari ke bawah.", 50)}</div>
{wa(1560)}</div>""")

# 4 TRIK 3–4
F.append(f"""<div class="s">
{img(foto("../assets/photos/senja/40-kayak-single-belakang-a-1753.jpg", 1080, 780, .5, .62), 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Trik 3 &amp; 4</div>
 {poin(3, "Biarkan <i>jadi siluet</i>", "Taruh orang, kayak, atau pohon di depan matahari.")}
 {poin(4, "Nyalakan <i>garis bantu</i>", "Cakrawala di garis bawah dan lurus.", 50)}</div>
{wa(1560)}</div>""")

# 5 TRIK 5 + KUIS (ruang stiker y ±1100–1480)
F.append(f"""<div class="s">
{img(foto("../assets/photos/senja/37-afterglow-kayak-pelampung-1814.jpg", 1080, 780, .5, .5), 0, 0, 1080, 780)}{label("Pukul 18.14")}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Trik 5</div>
 {poin(5, "Jangan <i>langsung pulang</i>", "Langit sering memerah lagi sekitar 20 menit setelah matahari hilang.")}</div>
{wa(1560)}</div>""")

# 6 CTA (teks di langit atas, kayak tetap terlihat di tengah)
F.append(f"""<div class="s" style="background:transparent">{latar("../assets/photos/senja/44-dua-kayak-emas-1743.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.6) 0%,rgba(40,25,15,.3) 28%,rgba(40,25,15,0) 42%,rgba(40,25,15,0) 66%,rgba(40,25,15,.75) 80%,rgba(40,25,15,.9) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px;text-align:center;color:#FBF4EC">
 <div class="judul" style="color:#FBF4EC;font-size:72px">Simpan dulu,<br><i style="color:#FDB15D">praktikkan di senja berikutnya.</i></div></div>
{wa(1500)}
<div class="sh" style="position:absolute;left:0;right:0;top:1610px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:200px;height:auto;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar"></div>
</div>""")

CSS = (C / "gaya.css").read_text() + "\n.s{height:1920px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + "".join(F) + '</body></html>')
print(len(F), "frame ->", H / "story.html")
