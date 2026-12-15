"""Gambar katalog WhatsApp Business (1080x1080, persegi) untuk produk "Tiket Malam Tahun Baru" Rp120.000/orang.
Isi dari data/fakta.md & data/ide-paket-tahun-baru-2027.md. Gaya sama dengan carousel 2026-12-15-paket-tahun-baru.
Jalankan dari konten-system/:
  python3 output/2026-12-15-katalog-wa/build.py
  python3 scripts/render_hq.py output/2026-12-15-katalog-wa/katalog.html output/2026-12-15-katalog-wa/ig --ukuran 1080x1080
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
WA = "0821-8903-3044"
MS = KS / "mentah/2026-12-senja-minggu-lalu"
MU = KS / "mentah/2026-12-unggahan-15des"
MP = KS.parent / "assets/photos/malam"
REG = {}


def foto(path, w, h, fx=.5, fy=.5):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


def img(src, x, y, w, h, extra=""):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" alt="">'


B = "outline:1.5px solid rgba(233,184,114,.75);outline-offset:-1px"
ORN = '<div class="orn"><i></i><b></b><i></i></div>'
LOGO = '<img src="../../../assets/logo-sunari-color-dark.png" style="width:{w}px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))" alt="SunaRi Beach Resort Selayar">'
F = []

# 1 SAMPUL PRODUK
bg = foto(MU / "tanpajam-gazebo-meja-senja.jpg", 1080, 1080, .6, .5)
REG[bg] = ("mentah/2026-12-unggahan-15des/tanpajam-gazebo-meja-senja.jpg", .6, .5)
F.append(f'''<div class="s" style="background:transparent"><img class="bg" src="{bg}" style="position:absolute;inset:0;width:1080px;height:1080px;object-fit:cover" alt="">
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(20,12,7,.55) 0%,rgba(20,12,7,.15) 25%,rgba(20,12,7,.3) 45%,rgba(20,12,7,.85) 66%,rgba(20,12,7,.95) 100%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:50px;text-align:center">{LOGO.format(w=250)}</div>
<div class="sh" style="position:absolute;left:0;right:0;top:640px;text-align:center">
 <div class="cap" style="font-size:66px;line-height:1.05">Malam Tahun Baru</div>
 <div class="skrip" style="font-size:96px;line-height:1.05">di tepi pantai</div>
 <div style="margin:16px 0 14px">{ORN}</div>
 <div class="kecil" style="font-size:26px;color:#F4E6D2">31 Desember 2026 · 17.30–00.30 WITA</div>
 <div style="display:flex;justify-content:center;align-items:baseline;gap:14px;margin-top:10px"><div class="cap" style="font-size:60px;text-transform:none">Rp120.000</div><div class="skrip" style="font-size:40px">/ orang</div></div></div>
</div>''')

# 2 SUDAH TERMASUK
termasuk = ["Masuk area acara", "Tempat duduk untuk ngobrol santai", "Makan malam prasmanan BBQ", "Api unggun",
            "Wi‑Fi &amp; toilet resort", "Parkir kendaraan", "Area aman kembang api sendiri, dijaga petugas"]
lt = "".join(f'<div class="li" style="gap:18px;padding:14px 0"><div class="dot"></div><div class="t">{p}</div></div>' for p in termasuk)
tiga = [foto(MP / "18-kelapa-dan-bintang.jpg", 316, 300, .5, .45), foto(MP / "17-tepi-pantai-lampu-gantung.jpg", 316, 300, .55, .6),
        foto(MP / "20-gazebo-berlampu-kelapa.jpg", 316, 300, .5, .62)]
F.append(f'''<div class="s">
{"".join(img(src, 48 + k * 334, 48, 316, 300, B) for k, src in enumerate(tiga))}
<div style="position:absolute;left:64px;right:64px;top:385px">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="kecil" style="font-size:24px">Sudah termasuk</div>
 <div class="kecil" style="font-size:24px;color:#F4E6D2"><span style="text-transform:none">Rp120.000 / orang</span></div></div>
 <div style="margin-top:8px">{lt}</div></div>
</div>''')

# 3 RANGKAIAN ACARA
acara = [("17.30", "Tamu datang"), ("18.15", "Senja terakhir 2026"), ("18.30", "Waktu santai, foto bersama"), ("20.00", "Makan malam · api unggun"),
         ("21.00", "Ngobrol santai bareng"), ("23.45", "Semua berkumpul di pantai"), ("00.00", "Hitung mundur 2027"), ("00.30", "Acara selesai")]
ra = "".join(f'<div class="li" style="padding:17px 0"><div class="j" style="width:140px;font-size:44px">{j}</div><div class="t">{t}</div></div>' for j, t in acara)
F.append(f'''<div class="s">
{img(foto(MS / "07des-1807-afterglow-langit.jpg", 1080, 260, .5, .45), 0, 0, 1080, 260)}
<div class="veil" style="left:0;top:0;width:1080px;height:260px;background:linear-gradient(180deg,rgba(20,12,7,.15),rgba(34,22,15,.97))"></div>
<div class="sh" style="position:absolute;left:64px;right:64px;top:70px">
 <div class="kecil" style="font-size:24px">Rangkaian acara · 31 Desember 2026</div>
 <div class="cap" style="font-size:54px;margin-top:8px;line-height:1.05">Satu malam, <span class="skrip" style="text-transform:none;letter-spacing:0;font-size:58px">dari senja ke 2027</span></div></div>
<div style="position:absolute;left:64px;right:64px;top:250px">{ra}</div>
</div>''')

# 4 KETENTUAN
aturan = ["<b>Kuota terbatas.</b> Terbuka untuk umum.", "<b>DP 50%</b>, pesan &amp; lunasi paling lambat <b>28 Des 2026</b>.",
          "Pembatalan oleh tamu: <b>tidak ada refund</b>.", "Dibatalkan panitia (cuaca buruk, dll.): <b>refund penuh</b>, maks. 1 minggu.",
          "Hujan ringan: acara pindah ke Bajoy Beach Resto.", "Boleh bawa snack, minuman &amp; kembang api sendiri.",
          "Belum termasuk kamar menginap."]
la = "".join(f'<div class="li" style="padding:19px 0"><div class="j" style="width:56px;font-size:42px">{k + 1}</div><div class="t">{t}</div></div>' for k, t in enumerate(aturan))
F.append(f'''<div class="s" style="background:#FBF4EC;color:#5A3E31">
<style>.s .k .li{{border-color:rgba(166,124,100,.35)}} .s .k .li .t b{{color:#C0592C;font-weight:700}} .s .k .li .j{{color:#C0592C}}</style>
<div class="k" style="position:absolute;left:64px;right:64px;top:60px">
 <div class="kecil" style="color:#A67C64;font-size:24px">Sebelum memesan</div>
 <div class="cap" style="font-size:58px;color:#5A3E31;margin-top:6px">Ketentuan</div>
 <div style="margin-top:6px">{la}</div></div>
</div>''')


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (KS / "output/2026-12-15-paket-tahun-baru/gaya.css").read_text() + "\n.s{height:1080px}\n.li .t{font-size:34px}\n"
(H / "katalog.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                                '</style></head><body>' + tandai("".join(F)) + '</body></html>')
print(len(F), "gambar ->", H / "katalog.html")
