"""Story 6 frame "Malam Tahun Baru di Tepi Pantai" (tiket acara 31 Des 2026), 1080x1920.
Pendamping carousel output/2026-12-15-paket-tahun-baru (gaya poster foto utama + kolom foto, palet gelap-emas SunaRi).
Nomor WhatsApp di setiap frame (aturan 18). Isi dari data/ide-paket-tahun-baru-2027.md & data/fakta.md.
Jalankan dari konten-system/:
  python3 output/2026-12-15-paket-tahun-baru-story/build.py
  python3 scripts/render_hq.py output/2026-12-15-paket-tahun-baru-story/story.html output/2026-12-15-paket-tahun-baru-story/ig --ukuran 1080x1920
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}
WA = "0821-8903-3044"
MS = KS / "mentah/2026-12-senja-minggu-lalu"
MU = KS / "mentah/2026-12-unggahan-15des"
MP = ROOT / "assets/photos/malam"


def foto(path, w, h, fx=.5, fy=.5, jernih=0.3):
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        im = warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), jernih)
        warna.simpan(im, out, 92)
    return f"edit/{out.name}"


def img(src, x, y, w, h, extra=""):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" alt="">'


BINGKAI = "outline:1.5px solid rgba(233,184,114,.75);outline-offset:-1px"
ORN = '<div class="orn"><i></i><b></b><i></i></div>'
WA_SVG = '<svg viewBox="0 0 32 32" fill="#FBF4EC"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'


def wa(top, teks=None):
    """Nomor WhatsApp wajib di setiap frame story (aturan 18)."""
    return f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div class="wa">{WA_SVG}{teks or "WhatsApp " + WA}</div></div>'


F = []

# 1 SAMPUL: foto utama + baris 3 foto
kecil3 = [foto(MS / "09des-1802-matahari-besar.jpg", 316, 400, .5, .5),
          foto(MP / "17-tepi-pantai-lampu-gantung.jpg", 316, 400, .55, .55),
          foto(MP / "20-gazebo-berlampu-kelapa.jpg", 316, 400, .5, .6)]
F.append(f'''<div class="s" id="f1">
{img(foto(MU / "tanpajam-gazebo-meja-senja.jpg", 1080, 1060, .6, .5), 0, 0, 1080, 1060)}
<div class="veil" style="left:0;top:0;width:1080px;height:1060px;background:linear-gradient(180deg,rgba(20,12,7,.6) 0%,rgba(20,12,7,.55) 30%,rgba(20,12,7,.2) 42%,rgba(20,12,7,.55) 62%,rgba(20,12,7,.95) 92%,#22160F 100%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:270px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:480px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))" alt="SunaRi Beach Resort Selayar"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:690px;text-align:center">
 <div class="cap" style="font-size:74px;line-height:1.08">Malam Tahun Baru</div>
 <div class="skrip" style="font-size:110px;line-height:1.05">di tepi pantai</div></div>
{"".join(img(src, 48 + k * 334, 1090, 316, 400, BINGKAI) for k, src in enumerate(kecil3))}
<div style="position:absolute;left:0;right:0;top:1520px;text-align:center">
 {ORN}
 <div class="kecil" style="font-size:26px;color:#F4E6D2;margin-top:18px">31 Desember 2026</div>
 <div class="kecil" style="font-size:24px;margin-top:10px"><span style="text-transform:none">Rp120.000 / orang</span> · Kuota terbatas</div></div>
{wa(1640)}
</div>''')

# 2 RANGKAIAN ACARA
acara = [("17.30", "Tamu datang", "Masuk area acara"), ("18.15", "Senja terakhir 2026", "Di bibir pantai"),
         ("18.30", "Waktu santai", "Foto bersama, jalan di pasir"), ("20.00", "Makan malam", "Prasmanan BBQ · api unggun dinyalakan"),
         ("21.00", "Ngobrol santai bareng", "Keluarga, teman, atau orang terkasih"), ("23.45", "Semua berkumpul", "Di bibir pantai"),
         ("00.00", "Hitung mundur 2027", "Kembang api dari tamu sendiri"), ("00.30", "Acara selesai", "")]
rows = "".join(f'<div class="li" style="padding:16px 0"><div class="j">{j}</div><div class="t">{t}' + (f'<small>{k}</small>' if k else '') + '</div></div>' for j, t, k in acara)
F.append(f'''<div class="s" id="f2">
{img(foto(MS / "07des-1807-afterglow-langit.jpg", 1080, 560, .5, .45), 0, 0, 1080, 560)}
<div class="veil" style="left:0;top:0;width:1080px;height:560px;background:linear-gradient(180deg,rgba(20,12,7,.35),rgba(20,12,7,.1) 35%,rgba(34,22,15,.97))"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px">
 <div class="kecil" style="font-size:24px">Rangkaian acara · 31 Desember</div>
 <div class="cap" style="font-size:66px;margin-top:12px;line-height:1.05">Satu malam,</div>
 <div class="skrip" style="font-size:74px;line-height:1.05">dari senja ke 2027</div></div>
<div style="position:absolute;left:72px;right:72px;top:575px">{rows}</div>
{wa(1590)}
</div>''')

# 3 NGOBROL SANTAI BARENG
poin = ["Tempat duduk berkelompok kecil", "Api unggun &amp; lampu hangat", "Boleh bawa snack &amp; minuman sendiri",
        "Tanpa pengeras suara, obrolan tetap hangat"]
lis = "".join(f'<div class="li" style="gap:20px;padding:20px 0"><div class="dot"></div><div class="t">{p}</div></div>' for p in poin)
F.append(f'''<div class="s" id="f3">
{img(foto(MP / "12-taman-kelapa-menuju-pantai.jpg", 1080, 930, .55, .5), 0, 0, 1080, 930)}
<div class="veil" style="left:0;top:0;width:1080px;height:930px;background:linear-gradient(180deg,rgba(20,12,7,.5) 0%,rgba(20,12,7,0) 25%,rgba(20,12,7,0) 70%,#22160F 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:300px">
 <div class="kecil" style="font-size:24px;color:#F4E6D2">Inti malam ini · 21.00</div></div>
<div style="position:absolute;left:72px;right:72px;top:900px">
 <div class="cap" style="font-size:66px;line-height:1.05">Ngobrol santai bareng</div>
 <div class="skrip" style="font-size:52px;line-height:1.15;margin-top:6px">keluarga, teman, atau orang terkasih</div>
 <div style="margin:26px 0 8px;justify-content:flex-start" class="orn"><i style="width:70px"></i><b></b><i style="width:70px"></i></div>
 {lis}</div>
{wa(1520)}
</div>''')

# 4 TIKET
termasuk = ["Masuk area acara", "Tempat duduk untuk ngobrol santai", "Makan malam prasmanan BBQ", "Api unggun",
            "Wi‑Fi &amp; toilet resort", "Parkir kendaraan", "Area aman kembang api sendiri, dijaga petugas"]
lt = "".join(f'<div class="li" style="gap:18px;padding:16px 0"><div class="dot"></div><div class="t">{p}</div></div>' for p in termasuk)
F.append(f'''<div class="s" id="f4">
{img(foto(MP / "18-kelapa-dan-bintang.jpg", 1080, 640, .5, .45), 0, 0, 1080, 640)}
<div class="veil" style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(180deg,rgba(20,12,7,.45) 0%,rgba(20,12,7,0) 30%,rgba(20,12,7,0) 60%,#22160F 100%)"></div>
<div style="position:absolute;left:72px;right:72px;top:560px">
 <div class="kecil" style="font-size:24px">Tiket malam tahun baru</div>
 <div style="display:flex;align-items:baseline;gap:18px;margin-top:6px"><div class="cap" style="font-size:88px;text-transform:none">Rp120.000</div><div class="skrip" style="font-size:56px">/ orang</div></div>
 <div class="kecil" style="font-size:24px;margin-top:20px;color:#F4E6D2">Sudah termasuk</div>
 <div style="margin-top:4px">{lt}</div>
 <div class="kecil" style="font-size:20px;margin-top:22px;color:#D9C6B0;letter-spacing:.18em">Boleh bawa snack &amp; minuman · Belum termasuk kamar</div></div>
{wa(1530)}
</div>''')

# 5 KETENTUAN (latar krem)
aturan = ["<b>Kuota terbatas.</b> Terbuka untuk umum.", "<b>DP 50%</b>, pelunasan paling lambat <b>28 Des 2026</b>.",
          "Pembatalan oleh tamu: <b>tidak ada refund</b>.", "Dibatalkan panitia (cuaca buruk, dll.): <b>refund penuh</b>, paling lambat 1 minggu.",
          "Hujan ringan: acara pindah ke Bajoy Beach Resto.", "Boleh bawa kembang api sendiri, di area yang ditentukan petugas.",
          "Acara 17.30–00.30 WITA, malam 31 Desember 2026."]
la = "".join(f'<div class="li" style="padding:24px 0"><div class="j" style="width:60px;font-size:44px">{k + 1}</div><div class="t">{t}</div></div>' for k, t in enumerate(aturan))
F.append(f'''<div class="s" id="f5" style="background:#FBF4EC;color:#5A3E31">
<style>#f5 .li{{border-color:rgba(166,124,100,.35)}} #f5 .li .t b{{color:#C0592C;font-weight:700}} #f5 .li .j{{color:#C0592C}}</style>
<div style="position:absolute;left:72px;right:72px;top:290px">
 <div class="kecil" style="color:#A67C64;font-size:24px">Sebelum memesan</div>
 <div class="cap" style="font-size:72px;color:#5A3E31;margin-top:10px">Ketentuan</div>
 <div style="margin:18px 0 6px;justify-content:flex-start" class="orn"><i style="width:70px;background:#C0592C"></i><b style="background:#C0592C"></b><i style="width:70px;background:#C0592C"></i></div>
 <div>{la}</div></div>
{wa(1530, "Pesan via WhatsApp " + WA)}
</div>''')

# 6 CTA
cta = foto(MS / "11des-1809-kelapa-merah-muda.jpg", 1080, 1920, .5, .5)
REG[cta] = ("mentah/2026-12-senja-minggu-lalu/11des-1809-kelapa-merah-muda.jpg", .5, .5)
F.append(f'''<div class="s" id="f6" style="background:transparent"><img class="bg" src="{cta}" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" alt="">
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(20,12,7,.55) 0%,rgba(20,12,7,.1) 30%,rgba(20,12,7,0) 45%,rgba(20,12,7,.55) 62%,rgba(20,12,7,.9) 78%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:300px;text-align:center">
 <div class="cap" style="font-size:68px">Senja terakhir 2026,</div>
 <div class="skrip" style="font-size:96px;line-height:1.05">kita lewati bersama?</div></div>
<div class="sh" style="position:absolute;left:60px;right:60px;top:1080px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:360px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))" alt="SunaRi Beach Resort Selayar">
 <div style="margin-top:14px">{ORN}</div>
 <div class="isi" style="margin-top:24px;font-size:34px">Simpan untuk liburanmu</div>
 <div class="isi" style="font-size:34px">Tag orang yang mau kamu ajak</div></div>
{wa(1450)}
<div class="sh kecil" style="position:absolute;left:0;right:0;top:1560px;text-align:center;font-size:22px">Kuota terbatas · Pesan &amp; lunasi sampai 28 Des 2026</div>
</div>''')


def tandai(html):
    for src, (mentah, fx, fy) in REG.items():
        html = html.replace(f'class="bg" src="{src}"', f'class="bg" src="{src}" data-mentah="{mentah}" data-fx="{fx}" data-fy="{fy}"')
    return html


CSS = (KS / "output/2026-12-15-paket-tahun-baru/gaya.css").read_text() + "\n.s{height:1920px}\n.li .t{font-size:33px}\n"
(H / "story.html").write_text('<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + CSS +
                              '</style></head><body>' + tandai("".join(F)) + '</body></html>')
print(len(F), "frame ->", H / "story.html")
