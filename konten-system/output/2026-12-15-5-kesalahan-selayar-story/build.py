"""Story 6 frame "5 Kesalahan Pertama Kali ke Selayar" (IDE-018), 1080x1920, pendamping carousel output/2026-12-15-5-kesalahan-selayar.
Tanpa poin kima. Ilustrasi sketsa pensil (scripts/ilustrasi.py). WhatsApp di setiap frame (aturan 18).
Teks di zona aman (y ≥ 270; ±250 px bawah kosong untuk stiker).
Jalankan dari konten-system/:
  python3 output/2026-12-15-5-kesalahan-selayar-story/build.py
  python3 scripts/render_hq.py output/2026-12-15-5-kesalahan-selayar-story/story.html output/2026-12-15-5-kesalahan-selayar-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
C = KS / "output/2026-12-15-5-kesalahan-selayar"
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


K = "../2026-12-15-5-kesalahan-selayar/"
F = []

# 1 HOOK (foto, sama dengan slide 1 carousel)
F.append(f'''<div class="s" style="background:transparent">{latar("../assets/photos/senja/74-matahari-menyentuh-laut-kapal.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(40,25,15,.3) 0%,rgba(40,25,15,0) 16%,rgba(40,25,15,.1) 48%,rgba(40,25,15,.72) 64%,rgba(40,25,15,.9) 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:1150px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Pertama kali ke Selayar?</div>
 <div class="judul" style="color:#FBF4EC;font-size:86px;margin-top:18px">Jangan berangkat<br>sebelum tahu</div>
 <div class="judul" style="color:#FDB15D;font-size:124px;font-style:italic">5 hal ini</div></div>
{wa(1585)}</div>''')

# 2 POLLING (ilustrasi koper menunggu)
F.append(f'''<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:300px">
 <div class="kicker">Jujur saja</div>
 <div class="judul" style="margin-top:20px;font-size:84px">Sudah pernah<br><i>ke Selayar?</i></div></div>
<div style="position:absolute;left:64px;top:1010px">{ilustrasi.senja_terlewat()}</div>
{wa(1540)}</div>''')

# 3 KESALAHAN 1–2
F.append(f'''<div class="s">
{img(K + "edit/peta-pesawat.png", 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Kesalahan 1 &amp; 2</div>
 {poin(1, "Mendarat dulu, <i>baru cari jemputan</i>", "Pesan jemputan paling lambat H-1, kirim jadwalmu.")}
 {poin(2, "Ke pantai <i>mepet jam senja</i>", "Datang 30 menit sebelumnya. Desember: ±18.00–18.15.", 50)}</div>
{wa(1560)}</div>''')

# 4 KESALAHAN 3–4
F.append(f'''<div class="s">
{img(K + "edit/07des-1807-afterglow-langit-1080x780.jpg", 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Kesalahan 3 &amp; 4</div>
 {poin(3, "Pulang begitu <i>matahari hilang</i>", "Tunggu sebentar, langit sering memerah lagi ±20 menit.")}
 {poin(4, "Air surut <i>tanpa persiapan</i>", "Sepatu karang, hindari bulu babi, kembali sebelum air naik.", 50)}</div>
{wa(1560)}</div>''')

# 5 KESALAHAN 5 + KUIS
F.append(f'''<div class="s">
{img(K + "edit/peta-kapal.png", 0, 0, 1080, 780)}
<div style="position:absolute;left:72px;right:72px;top:830px">
 <div class="kicker" style="margin-bottom:30px">Kesalahan 5</div>
 {poin(5, "Mengira kapal langsung <i>berangkat tiap hari</i>", "Feri penyeberangan ada tiap hari. Kapal langsung Makassar–Benteng tidak.")}</div>
{wa(1560)}</div>''')

# 6 CTA (ilustrasi tenang di pantai)
F.append(f'''<div class="s" style="{PEACH}">{KERTAS}
<div style="position:absolute;left:72px;right:72px;top:320px;text-align:center">
 <div class="judul" style="font-size:76px">Datang siap,<br><i>tinggal menikmati senja.</i></div>
 <div class="isi" style="margin-top:30px;font-size:36px">Mau dibantu atur jemputan &amp; perjalananmu?</div></div>
<div style="position:absolute;left:64px;top:760px">{ilustrasi.tenang_di_pantai()}</div>
{wa(1260)}
<div style="position:absolute;left:0;right:0;top:1400px;text-align:center">
 <img src="../../../assets/logo-sunari-color.png" style="width:240px;height:auto" alt="SunaRi Beach Resort Selayar"></div>
</div>''')

CSS = (C / "gaya.css").read_text() + "\n.s{height:1920px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + "".join(F) + '</body></html>')
print(len(F), "frame ->", H / "story.html")
