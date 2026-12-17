"""Carousel feed 9 slide "Peta Spot Foto Senja di SunaRi" (IDE-027, Senja & suasana), 1080x1350.
Susunan sistem/formula-carousel.md: Hook → Masalah + peta (nilai) → 6 spot (contoh, foto asli ber-jam EXIF) → CTA.
Peta = ilustrasi tinta kuas skematis (scripts/ilustrasi.peta_spot), BUKAN skala; urutan titik dicek pemilik sebelum posting.
Nama titik deskriptif (bukan nama resmi). Tips = pengetahuan umum foto; jam terbenam Desember dari data/fakta.md.
Jalankan dari konten-system/:
  python3 output/2026-12-17-peta-spot-senja/build.py
  python3 scripts/render_hq.py output/2026-12-17-peta-spot-senja/carousel.html output/2026-12-17-peta-spot-senja/ig --ukuran 1080x1350
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna, ilustrasi

KERTAS = ilustrasi.kertas(1080, 1350)
PAPER = ilustrasi.LATAR
ED = H / "edit"; ED.mkdir(exist_ok=True)
M = "mentah/2026-12-senja-minggu-lalu/"
WA = "0821-8903-3044"
N = 9
S = []


def latar(rel, fx=.5, fy=.5):
    """Foto penuh 1080x1350; render_hq mengambil ulang dari file asli resolusi penuh (data-mentah)."""
    src = ED / (pathlib.Path(rel).stem + "-1080x1350.jpg")
    if not src.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(KS / rel), (2160, 2700), (fx, fy)), .3), src, 92)
    return (f'<img class="bg" src="edit/{src.name}" data-mentah="{rel}" data-fx="{fx}" data-fy="{fy}" '
            'style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover" alt="">')


def foot(i, gelap=False):
    c = ' style="color:#F4E6D2;border-color:rgba(251,244,236,.35)"' if gelap else ''
    return f'<div class="foot"{c}><span>SunaRi · Selayar</span><span>{i:02d} / {N}' + ('&nbsp;&nbsp;·&nbsp;&nbsp;Geser →' if i < N else '') + '</span></div>'


def bulat(n, d=56, fs=32):
    return (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{d}px;height:{d}px;border-radius:50%;'
            f'background:#FF8A5C;color:#fff;font-family:Playfair;font-size:{fs}px;flex:none;text-shadow:none">{n}</span>')


ATAS = 'background:linear-gradient(180deg,rgba(30,18,10,.74) 0%,rgba(30,18,10,.55) 24%,rgba(30,18,10,0) 46%)'

# (no, nama, file, fx, fy, jam, tanggal, tips)
SPOT = [
    (1, "Pohon &amp; kayak di pasir", M + "12des-1735-pohon-kayak.jpg", .5, .55, "17.35", "12 Des",
     "Golden hour dimulai. Cahaya hangat, warna lebih hidup."),
    (2, "Ayunan raksasa", M + "07des-1747-ayunan-raksasa.jpg", .5, .45, "17.47", "7 Des",
     "Foto dari belakang saat ayunan paling tinggi. Jadi siluet."),
    (3, "Bawah pohon ketapang", M + "06des-1754-kayak-bawah-daun.jpg", .5, .5, "17.54", "6 Des",
     "Jadikan daun bingkai atas, kayak di laut jadi titik fokus."),
    (4, "Meja bertirai tepi pantai", M + "09des-1802-berdua-bawah-tirai.jpg", .5, .55, "18.02", "9 Des",
     "Duduk menghadap laut, minta teman memotret dari belakang."),
    (5, "Bingkai daun kelapa", M + "09des-1803-daun-kelapa-matahari.jpg", .62, .5, "18.03", "9 Des",
     "Tunggu matahari menyentuh laut. Desember sekitar 18.00–18.15."),
    (6, "Gazebo berlampu", M + "09des-1829-blue-hour-gazebo.jpg", .5, .6, "18.29", "9 Des",
     "Jangan langsung pulang. Lampu menyala, langit masih biru keunguan."),
]

PENDEK = ["Pohon &amp; kayak", "Ayunan raksasa", "Bawah ketapang", "Meja bertirai", "Daun kelapa", "Gazebo berlampu"]

# 01 HOOK
S.append(f"""<div class="s" style="background:transparent">{latar(M + "09des-1802-matahari-besar.jpg", .5, .5)}
<div class="veil" style="inset:0;{ATAS}"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:110px;color:#FBF4EC">
 <div class="kicker" style="color:#FDB15D">Peta spot foto senja · SunaRi</div>
 <div class="judul" style="color:#FBF4EC;font-size:84px;margin-top:18px">Simpan peta ini<br>sebelum ke <i style="color:#FDB15D">Selayar</i></div>
 <div class="isi" style="color:#FBF4EC;font-size:36px;margin-top:22px">6 titik foto, urut jamnya. Geser →</div></div>
{foot(1, True)}</div>""")

# 02 MASALAH + PETA
k = 1000 / ilustrasi.PETA_VB[0]
PX, PY = 40, 380
pin = "".join(f'<div style="position:absolute;left:{PX + x * k - 28:.0f}px;top:{PY + y * k - 28:.0f}px">{bulat(n)}</div>'
              for n, (x, y) in enumerate(ilustrasi.PETA_TITIK, 1))
leg = "".join(f'<div style="display:flex;align-items:center;gap:16px;height:62px">{bulat(n, 44, 26)}'
              f'<span class="isi" style="font-size:30px">{nama}</span>'
              f'<span style="margin-left:auto;font-weight:600;font-size:26px;color:#C0592C">{jam}</span></div>'
              for (n, _, _, _, _, jam, _, _), nama in zip(SPOT, PENDEK))
S.append(f"""<div class="s" style="{PAPER}">{KERTAS}
<div style="position:absolute;left:64px;right:64px;top:84px">
 <div class="kicker">Pernah begini?</div>
 <div class="judul" style="margin-top:14px;font-size:64px">Senja tidak menunggu<br><i>kamu mencari tempat</i></div>
 <div class="isi" style="margin-top:16px;font-size:32px">Ini 6 titik foto di SunaRi, urut jamnya.</div></div>
<div style="position:absolute;left:{PX}px;top:{PY}px">{ilustrasi.peta_spot(1000)}</div>{pin}
<div style="position:absolute;right:64px;top:{PY + 498}px;font-size:20px;font-weight:600;letter-spacing:.08em;color:#A67C64">Ilustrasi, bukan skala</div>
<div style="position:absolute;left:64px;right:64px;top:{PY + 548}px;display:grid;grid-template-columns:1fr 1fr;column-gap:48px">
 {leg}</div>
{foot(2)}</div>""")
# legend 2 kolom: urutan baris = 1,2 / 3,4 / 5,6

# 03–08 SPOT
for n, nama, f, fx, fy, jam, tgl, tips in SPOT:
    S.append(f"""<div class="s" style="background:transparent">{latar(f, fx, fy)}
<div class="veil" style="inset:0;{ATAS}"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:96px;color:#FBF4EC">
 <div style="display:flex;align-items:center;gap:20px">{bulat(n, 64, 36)}<span class="kicker" style="color:#FDB15D">Spot {n} dari 6 · pukul {jam}</span></div>
 <div class="judul" style="color:#FBF4EC;font-size:70px;margin-top:20px">{nama}</div>
 <div class="isi" style="color:#FBF4EC;font-size:34px;margin-top:16px">{tips}</div></div>
<div style="position:absolute;right:40px;bottom:120px;background:rgba(30,18,10,.55);color:#FBF4EC;font-weight:600;font-size:24px;letter-spacing:.06em;padding:10px 20px;border-radius:999px">Foto asli · {tgl}, {jam}</div>
{foot(n + 2, True)}</div>""")

# 09 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
S.append(f"""<div class="s" style="background:transparent">{latar(M + "09des-1815-kayak-emas.jpg", .5, .5)}
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(30,18,10,.7) 0%,rgba(30,18,10,.5) 40%,rgba(30,18,10,.1) 62%,rgba(30,18,10,0) 100%)"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:120px;text-align:center;color:#FBF4EC">
 <div class="judul" style="color:#FBF4EC;font-size:64px">Satu sore, enam titik.</div>
 <div class="judul" style="color:#FDB15D;font-size:70px;font-style:italic">Senjanya menunggumu.</div>
 <div style="margin:28px auto 24px;width:240px;height:1.5px;background:#FDB15D"></div>
 <div class="isi">Simpan untuk liburanmu · Tag orang yang mau kamu ajak</div>
 <div style="margin-top:28px"><span class="wa">{WA_SVG}WhatsApp {WA}</span></div>
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:210px;height:auto;margin-top:28px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt="SunaRi Beach Resort Selayar"></div>
</div>""")

assert len(S) == N
CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + "".join(S) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
