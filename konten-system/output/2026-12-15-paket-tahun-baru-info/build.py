"""Satu gambar story 1080x1920 berisi info lengkap Malam Tahun Baru di tepi pantai (31 Des 2026).
Isi dari data/fakta.md & data/ide-paket-tahun-baru-2027.md. WhatsApp wajib (aturan 18).
Jalankan dari konten-system/:
  python3 output/2026-12-15-paket-tahun-baru-info/build.py
  python3 scripts/render_hq.py output/2026-12-15-paket-tahun-baru-info/story.html output/2026-12-15-paket-tahun-baru-info/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
WA = "0821-8903-3044"


def foto(path, w, h, fx=.5, fy=.5):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        warna.simpan(warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), .3), out, 92)
    return f"edit/{out.name}"


LOGO = '<img src="../../../assets/logo-sunari-color-dark.png" style="width:400px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.6))" alt="SunaRi Beach Resort Selayar">'
WA_SVG = '<svg viewBox="0 0 32 32" fill="#FBF4EC"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'

acara = [("17.30", "Tamu datang"), ("18.15", "Senja terakhir 2026"), ("18.30", "Waktu santai"), ("20.00", "Makan malam"),
         ("21.00", "Ngobrol santai bareng"), ("23.45", "Semua berkumpul"), ("00.00", "Hitung mundur 2027"), ("00.30", "Selesai")]
termasuk = ["Masuk area acara", "Tempat duduk santai", "Makan malam BBQ", "Api unggun",
            "Wi‑Fi &amp; toilet resort", "Parkir kendaraan", "Area kembang api dijaga"]
aturan = ["<b>DP 50%</b>, pesan &amp; lunasi paling lambat <b>28 Des 2026</b>",
          "Batal oleh tamu: <b>tidak ada refund</b>",
          "Batal oleh panitia (cuaca dll.): <b>refund penuh</b> ≤ 1 minggu",
          "Hujan ringan: pindah ke Bajoy Beach Resto",
          "Boleh bawa snack, minuman &amp; kembang api"]

ra = "".join(f'<div class="r"><span class="jm">{j}</span><span>{t}</span></div>' for j, t in acara)
rt = "".join(f'<div class="r"><i class="dt"></i><span>{t}</span></div>' for t in termasuk)
rk = "".join(f'<div class="r"><i class="dt"></i><span>{t}</span></div>' for t in aturan)

CSS = (KS / "output/2026-12-15-paket-tahun-baru/gaya.css").read_text() + """
.s{height:1920px}
.kol{position:absolute;top:0}
.kol h3{font-weight:600;font-size:23px;letter-spacing:.24em;text-transform:uppercase;color:var(--emas);margin-bottom:10px}
.r{display:flex;gap:14px;align-items:baseline;font-size:28px;line-height:1.3;font-weight:500;padding:6px 0;border-bottom:1px solid rgba(233,184,114,.22)}
.r:last-child{border-bottom:none}
.jm{flex:none;width:96px;font-family:Playfair;font-size:31px;color:var(--emas2)}
.dt{flex:none;width:10px;height:10px;transform:rotate(45deg);background:var(--emas);margin-top:-2px;align-self:center}
.r b{color:var(--emas2);font-weight:700}
.panel{position:absolute;left:48px;right:48px;border:1.5px solid rgba(233,184,114,.5);padding:26px 34px}
"""

MS = KS / "mentah/2026-12-senja-minggu-lalu"
MP = KS.parent / "assets/photos/malam"
B3 = "outline:1.5px solid rgba(233,184,114,.75);outline-offset:-1px"
tiga = [foto(MS / "09des-1802-matahari-besar.jpg", 316, 210, .5, .5),
        foto(MP / "17-tepi-pantai-lampu-gantung.jpg", 316, 210, .55, .6),
        foto(MP / "20-gazebo-berlampu-kelapa.jpg", 316, 210, .5, .62)]
STRIP = "".join(f'<img class="ph" src="{src}" style="left:{48 + k * 334}px;top:665px;width:316px;height:210px;{B3}" alt="">' for k, src in enumerate(tiga))

html = f'''<div class="s">
<img class="ph" src="{foto(KS / 'mentah/2026-12-unggahan-15des/tanpajam-gazebo-meja-senja.jpg', 1080, 560, .6, .5)}" style="left:0;top:0;width:1080px;height:560px" alt="">
<div class="veil" style="left:0;top:0;width:1080px;height:560px;background:linear-gradient(180deg,rgba(20,12,7,.6) 0%,rgba(20,12,7,.45) 30%,rgba(20,12,7,.25) 45%,rgba(20,12,7,.75) 72%,#22160F 100%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:150px;text-align:center">{LOGO}</div>
<div class="sh" style="position:absolute;left:0;right:0;top:335px;text-align:center">
 <div class="cap" style="font-size:64px;line-height:1.05">Malam Tahun Baru</div>
 <div class="skrip" style="font-size:92px;line-height:1.05">di tepi pantai</div>
 <div style="margin-top:14px" class="orn"><i></i><b></b><i></i></div></div>
<div style="position:absolute;left:48px;right:48px;top:555px;display:flex;justify-content:space-between;align-items:baseline">
 <div><div class="kecil" style="font-size:24px;color:#F4E6D2">31 Desember 2026</div><div class="kecil" style="font-size:22px;margin-top:6px">17.30–00.30 WITA</div></div>
 <div style="display:flex;align-items:baseline;gap:12px"><div class="cap" style="font-size:66px;text-transform:none">Rp120.000</div><div class="skrip" style="font-size:42px">/ orang</div></div></div>
{STRIP}
<div class="panel" style="top:900px;padding:20px 34px;display:flex;gap:34px">
 <div style="flex:0 0 430px"><h3 class="kecil" style="font-size:23px;margin-bottom:8px">Rangkaian acara</h3>{ra}</div>
 <div style="width:1.5px;background:rgba(233,184,114,.45)"></div>
 <div style="flex:1"><h3 class="kecil" style="font-size:23px;margin-bottom:8px">Sudah termasuk</h3>{rt}</div></div>
<div style="position:absolute;left:48px;right:48px;top:1440px">
 <div class="kecil" style="font-size:23px;margin-bottom:6px">Ketentuan</div>{rk}</div>
<div style="position:absolute;left:0;right:0;top:1735px;text-align:center"><div class="wa" style="font-size:32px;padding:16px 36px">{WA_SVG}Pesan via WhatsApp {WA}</div></div>
<div class="kecil" style="position:absolute;left:0;right:0;top:1830px;text-align:center;font-size:20px;letter-spacing:.16em">Terbuka untuk umum · Kuota terbatas · Belum termasuk kamar</div>
</div>'''
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>' + html + '</body></html>')
print("->", H / "story.html")
