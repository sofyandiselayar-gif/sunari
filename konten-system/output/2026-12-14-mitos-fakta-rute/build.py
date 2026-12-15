"""Carousel feed 10 slide "Mitos vs Fakta: Selayar susah dijangkau?" (IDE-015), 1080x1350.
Naskah: data/konsep/IDE-015-NASKAH.md · fakta & sumber: data/konsep/IDE-015-mitos-fakta-rute.md
Peta: ../assets/maps (dipotong tanpa diperbesar). Foto: mentah/ dan ../assets/photos (tanpa wajah).
Jalankan dari konten-system/:
  python3 output/2026-12-14-mitos-fakta-rute/build.py
  python3 scripts/render_hq.py output/2026-12-14-mitos-fakta-rute/carousel.html output/2026-12-14-mitos-fakta-rute/ig --ukuran 1080x1350
"""
import sys, pathlib
from PIL import Image
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}
N = 10
WA = "0821-8903-3044"
W = 936  # lebar bingkai di slide krem


def foto(path, fx=.5, fy=.5, size=(2160, 2700), mentah=True):
    """Foto -> edit/. mentah=True: dipakai sebagai latar penuh (render_hq memakai file asli)."""
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{size[0]}x{size[1]}.jpg"
    if not out.exists():
        im = warna.jernihkan(warna.perkecil(warna.buka_srgb(p), size, (fx, fy)), 0.3)
        warna.simpan(im, out, 93)
    if mentah:
        REG[f"edit/{out.name}"] = (str(p.relative_to(KS)) if p.is_relative_to(KS) else "../" + str(p.relative_to(ROOT)), fx, fy)
    return f"edit/{out.name}"


def peta(nama, y0, y1, x0=0, x1=1080):
    """Potong peta 1080x1920 apa adanya (tanpa diperbesar)."""
    out = ED / f"{nama}-{y0}-{y1}.png"
    if not out.exists():
        Image.open(ROOT / "assets/maps" / f"{nama}.png").convert("RGB").crop((x0, y0, x1, y1)).save(out)
    return f"edit/{out.name}", round(W * (y1 - y0) / (x1 - x0))


def foot(i):
    return f'<div class="foot"><span>SunaRi · Selayar</span><span>{i:02d} / {N}' + ('&nbsp;&nbsp;·&nbsp;&nbsp;Geser →' if i < N else '') + '</span></div>'


def row(t, w="", num=None, warna_num=None):
    n = f'<div class="num" style="background:{warna_num or "#A67C64"}">{num}</div>' if num else ''
    ww = f'<div class="w">{w}</div>' if w else ''
    return f'<div class="row">{n}<div class="t">{t}</div>{ww}</div>'


def slide_mitos(i, mitos, fakta, gambar, tinggi, rows, note="", top_frame=372):
    rows_top = top_frame + tinggi + 22
    nt = f'<div class="note">{note}</div>' if note else ''
    return f'''<div class="s cream" id="s{i:02d}"><div class="top">
<div class="mitos"><span class="pill m">Mitos</span><s>“{mitos}”</s></div>
<div class="fakta"><span class="pill f">Fakta</span><h1>{fakta}</h1></div></div>
<img class="frame" src="{gambar}" style="top:{top_frame}px;height:{tinggi}px" alt="">
<div class="rows" style="top:{rows_top}px">{"".join(rows)}{nt}</div>{foot(i)}</div>'''


R1, R2, R3 = "#E8674A", "#2B8289", "#D8932D"  # warna nomor rute di peta
S = []

# 01 HOOK
S.append(f'''<div class="s" id="s01"><img class="bg" src="{foto(KS / 'mentah/2026-12-senja-minggu-lalu/06des-1802-matahari-cakrawala.jpg', .5, .5)}" alt="">
<div class="veil" style="background:linear-gradient(180deg,rgba(25,13,6,.62) 0%,rgba(25,13,6,.3) 34%,rgba(25,13,6,0) 50%,rgba(25,13,6,0) 84%,rgba(25,13,6,.3) 100%)"></div>
<div class="txt sh" style="top:104px"><div class="kick">Mitos vs Fakta · Rute ke SunaRi</div>
<h1>Selayar susah<br>dijangkau?</h1><h2>Geser, ini faktanya.</h2></div>{foot(1)}</div>''')

# 02 TIGA JALAN
g, h = peta("03_tiga_rute", 580, 1310)
leg = ('<div class="row" style="justify-content:space-between;border:none">'
       f'<div style="display:flex;align-items:center;gap:14px"><div class="num" style="background:{R1}">1</div><div class="t"><b>Pesawat</b><br><span style="font-size:24px">paling cepat</span></div></div>'
       f'<div style="display:flex;align-items:center;gap:14px"><div class="num" style="background:{R2}">2</div><div class="t"><b>Darat + feri</b><br><span style="font-size:24px">lewat pemandangan</span></div></div>'
       f'<div style="display:flex;align-items:center;gap:14px"><div class="num" style="background:{R3}">3</div><div class="t"><b>Kapal</b><br><span style="font-size:24px">tanpa transit</span></div></div></div>')
S.append(slide_mitos(2, "Cuma bisa lewat laut.", "Ada <em>3 jalan</em> dari Makassar.", g, h, [leg]))

# 03 PESAWAT
g, h = peta("04_rute1_pesawat", 560, 1340)
S.append(slide_mitos(3, "Terbangnya lama.", "Makassar–Selayar <em>±45 menit</em> di udara.", g, h,
    [row("Sultan Hasanuddin → <b>H. Aroeppala</b>", "±45 mnt", "1", R1)], "Jadwal mengikuti maskapai, cek dari H-7 ya."))

# 04 TIBA PAGI
g = foto(ROOT / "assets/photos/senja/36-jalan-setapak-taman-golden.jpg", .5, .42, size=(1872, 1040), mentah=False)
S.append(slide_mitos(4, "Tiba pagi, harus menunggu check-in.", "<em>Titip barang</em> di resort, lalu lanjut land tour.", g, 520,
    [row("Pesawat tiba <b>pagi</b> di Selayar", "", "1"),
     row("Bandara ke SunaRi", "±10–15 mnt", "2"),
     row("Titip barang, <b>jalan-jalan dulu</b>", "", "3")], "Kamar belum siap? Tenang, kopermu aman bersama kami."))

# 05 DARAT + FERI
g, h = peta("05_rute2_darat_feri", 590, 1310)
S.append(slide_mitos(5, "Jalur darat bikin capek.", "Anggap saja <em>road trip</em> lewat laut.", g, h,
    [row("Terminal Malengkeri → <b>Bira</b>", "±4–5 jam", "1", R2),
     row("Feri → <b>Pamatata</b> <span style='font-size:24px'>(pagi &amp; siang)</span>", "±2 jam", "2", R2),
     row("Pamatata → <b>SunaRi</b>", "±1–1,5 jam", "3", R2)]))

# 06 SLEEPER BUS (foto unggahan pemilik 14 Des 2026)
g = foto(KS / "mentah/2026-12-transportasi/15des-0706-sleeper-bus.jpg", .4, .6, size=(1872, 1520), mentah=False)
S.append(slide_mitos(6, "Lewat darat harus nyetir sendiri.", "Ada <em>sleeper bus</em> sampai Selayar.", g, 760,
    [row("Sleeper bus Makassar → <b>Selayar</b>, tiket sudah termasuk feri", "", "✓", R2)], "Tinggal rebahan, nikmati jalannya.", top_frame=300))

# 07 KAPAL (slide jujur)
g, h = peta("06_rute3_kapal_laut", 590, 1316)
S.append(slide_mitos(7, "Kapal ke Selayar ada tiap hari.", "Kapal langsung <em>tidak tiap hari</em>. Cek dulu, ya.", g, h,
    [row("KM Dharma Kartika III → <b>Benteng</b>", "±10–11 jam", "1", R3),
     row("Pelabuhan Benteng → <b>SunaRi</b>", "±20–30 mnt", "2", R3)], "Berangkat malam, tiba pagi. Tidur di laut, bangun di Selayar."))

# 08 KAMI ATUR
g, h = peta("07_pulau_selayar", 440, 1250)
S.append(slide_mitos(8, "Sampai Selayar, cari transport sendiri.", "<em>Kami atur</em> dari Makassar sampai Selayar.", g, h,
    [row("Atau kami jemput di <b>Aroeppala · Benteng · Pamatata</b>", "", "✓", "#FF8A5C")],
    "Mobil privat dengan sopir, 1 mobil untuk 4 tamu + 4 koper."))

# 09 PILIH JALANMU
IK = {
 "pesawat": '<path d="M4 26 L40 18 q6 -1 4 4 L10 30 Z M18 22 L12 8 h5 l10 12 M20 28 l-4 10 h4 l8 -10" stroke="#C0592C" stroke-width="2.4" fill="none" stroke-linejoin="round"/>',
 "feri": '<path d="M6 30 L42 30 L36 38 H12 Z M12 30 V20 H34 V30 M18 20 V13 H28 V20 M4 43 q5 -3 10 0 t10 0 t10 0 t10 0" stroke="#2B8289" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>',
 "malam": '<path d="M30 6 a16 16 0 1 0 12 26 a13 13 0 0 1 -12 -26 Z M10 8 l1 3 l3 1 l-3 1 l-1 3 l-1 -3 l-3 -1 l3 -1 Z" stroke="#D8932D" stroke-width="2.4" fill="none" stroke-linejoin="round"/>'}
def pil(ik, t, w):
    return f'<div class="row"><div class="ico"><svg viewBox="0 0 48 48">{IK[ik]}</svg></div><div class="t">{t}</div><div class="w">{w}</div></div>'
S.append(f'''<div class="s cream pilih" id="s09"><div class="top" style="top:96px">
<div class="kick" style="color:#A67C64">Simpan untuk rencana tripmu</div>
<h1 style="font-size:104px;margin-top:20px">Pilih <em>jalanmu.</em></h1></div>
<div class="rows" style="top:470px">
{pil("pesawat", "Mau <b>cepat</b>", "pesawat ±45 mnt")}
{pil("feri", "Mau <b>lihat laut</b>", "darat + feri")}
{pil("malam", "Mau <b>tidur di jalan</b>", "kapal malam")}
<div class="note" style="margin-top:46px;font-size:38px;line-height:1.3">Tidak mau repot memilih?<br>Biar kami atur dari Makassar.</div></div>{foot(9)}</div>''')

# 10 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#FBF4EC"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
SIMPAN = '<svg viewBox="0 0 40 40" fill="none" stroke="#C0592C" stroke-width="2.4" stroke-linejoin="round"><path d="M10 5 H30 V35 L20 27 L10 35 Z"/></svg>'
TAG = '<svg viewBox="0 0 40 40" fill="none" stroke="#C0592C" stroke-width="2.4" stroke-linecap="round"><circle cx="20" cy="14" r="7"/><path d="M7 35 q13 -16 26 0"/></svg>'
S.append(f'''<div class="s" id="s10"><img class="bg" src="{foto(KS / 'mentah/2026-12-senja-minggu-lalu/09des-1803-daun-kelapa-matahari.jpg', .5, .5)}" alt="">
<div class="veil" style="background:linear-gradient(180deg,rgba(25,13,6,.6) 0%,rgba(25,13,6,.28) 32%,rgba(25,13,6,0) 48%)"></div>
<div class="txt sh" style="top:96px"><h1 style="font-size:84px">Perjalanannya<br>kami bantu.</h1><h2>Senjanya menunggumu.</h2></div>
<div class="bar"><div class="ajak"><div>{SIMPAN}Simpan untuk<br>liburanmu</div><div>{TAG}Tag orang yang<br>mau kamu ajak</div></div>
<div class="cfoot"><div class="btn">{WA_SVG}WhatsApp {WA}</div>
<div class="small">SunaRi Beach Resort<br>Selayar · Pantai Sunari</div></div></div></div>''')

assert len(S) == N


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (H / "gaya.css").read_text()
(H / "carousel.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                 '</style></head><body>' + "".join(tandai(x) for x in S) + '</body></html>')
print(N, "slide ->", H / "carousel.html")
