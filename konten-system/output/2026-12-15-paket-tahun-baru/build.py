"""Carousel feed 8 slide "Malam Tahun Baru di Tepi Pantai" (paket acara 31 Des 2026), 1080x1350.
Tata letak terinspirasi poster foto-utama + kolom 3 foto (referensi pemilik), dengan gaya SunaRi:
Playfair Display + Montserrat, krem, emas senja, coral. Isi dari data/ide-paket-tahun-baru-2027.md (keputusan pemilik).
Jalankan dari konten-system/:
  python3 output/2026-12-15-paket-tahun-baru/build.py
  python3 scripts/render_hq.py output/2026-12-15-paket-tahun-baru/carousel.html output/2026-12-15-paket-tahun-baru/ig --ukuran 1080x1350
"""
import sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
ROOT = KS.parent
sys.path.insert(0, str(KS / "scripts"))
import warna

ED = H / "edit"; ED.mkdir(exist_ok=True)
REG = {}
N = 8
WA = "0821-8903-3044"
MS = KS / "mentah/2026-12-senja-minggu-lalu"
MP = ROOT / "assets/photos/malam"


def foto(path, w, h, fx=.5, fy=.5, jernih=0.3):
    """Potong foto ke ukuran panel x2 (dirender 2x lalu diperkecil oleh render_hq)."""
    p = pathlib.Path(path)
    out = ED / f"{p.stem}-{w}x{h}.jpg"
    if not out.exists():
        im = warna.jernihkan(warna.perkecil(warna.buka_srgb(p), (w * 2, h * 2), (fx, fy)), jernih)
        warna.simpan(im, out, 92)
    return f"edit/{out.name}"


def img(src, x, y, w, h, extra=""):
    return f'<img class="ph" src="{src}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" alt="">'


def foot(i):
    return f'<div class="foot"><span style="text-transform:none;letter-spacing:.12em">SunaRi · Selayar</span><span>{i:02d} / {N}' + ('&nbsp;&nbsp;·&nbsp;&nbsp;Geser →' if i < N else '') + '</span></div>'


ORN = '<div class="orn"><i></i><b></b><i></i></div>'
S = []

# 01 SAMPUL: foto utama kiri + kolom 3 foto kanan
HW = 704
kanan = [foto(MS / "09des-1802-matahari-besar.jpg", 364, 442, .5, .5),
         foto(MP / "17-tepi-pantai-lampu-gantung.jpg", 364, 442, .55, .55),
         foto(MP / "20-gazebo-berlampu-kelapa.jpg", 364, 442, .5, .6)]
kol = "".join(img(src, HW + 12, i * 454, 364, 442, "outline:1.5px solid rgba(233,184,114,.7);outline-offset:-1px") for i, src in enumerate(kanan))
MH = 500   # tinggi panel macet (hook: "Tahun baru di jalanan macet vs di tepi pantai")
S.append(f'''<div class="s" id="s01">
{img(foto(KS / "mentah/2026-12-unggahan-15des/tanpajam-macet-jalan-malam.jpg", HW, MH, .5, .55), 0, 0, HW, MH, "filter:saturate(.8)")}
<div class="veil" style="left:0;top:0;width:{HW}px;height:{MH}px;background:linear-gradient(180deg,rgba(20,12,7,.35) 0%,rgba(20,12,7,.15) 45%,rgba(20,12,7,.8) 100%)"></div>
<div class="sh" style="position:absolute;left:0;width:{HW}px;top:{MH - 82}px;text-align:center">
 <div class="isi" style="font-size:34px;font-weight:600;color:#F4E6D2">Tahun baru di jalanan macet</div></div>
{img(foto(KS / "mentah/2026-12-unggahan-15des/tanpajam-gazebo-meja-senja.jpg", HW, 1350 - MH, .6, .45), 0, MH, HW, 1350 - MH)}
<div class="veil" style="left:0;top:{MH}px;width:{HW}px;height:{1350 - MH}px;background:linear-gradient(180deg,rgba(20,12,7,.55) 0%,rgba(20,12,7,.15) 20%,rgba(20,12,7,.25) 35%,rgba(20,12,7,.75) 55%,rgba(20,12,7,.95) 80%)"></div>
<div class="garis" style="left:0;top:{MH}px;width:{HW}px;height:1.5px"></div>
<div style="position:absolute;left:{HW // 2 - 40}px;top:{MH - 40}px;width:80px;height:80px;border-radius:50%;background:#22160F;border:1.5px solid var(--emas);display:flex;align-items:center;justify-content:center"><span class="skrip" style="font-size:44px;line-height:1;margin-top:-6px">vs</span></div>
<div class="garis" style="left:{HW + 5}px;top:0;width:1.5px;height:1350px"></div>
{kol}
<div class="sh" style="position:absolute;left:0;width:{HW}px;top:{MH + 70}px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:230px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))" alt="SunaRi Beach Resort Selayar"></div>
<div class="sh" style="position:absolute;left:0;width:{HW}px;top:880px;text-align:center">
 <div class="cap" style="font-size:58px;line-height:1.1">Malam Tahun Baru</div>
 <div class="skrip" style="font-size:92px;line-height:1;margin-top:-2px">di tepi pantai</div>
 <div style="margin:22px 0 18px">{ORN}</div>
 <div class="kecil" style="font-size:23px;color:#F4E6D2">31 Desember 2026</div>
 <div class="kecil" style="font-size:23px;margin-top:12px"><span style="text-transform:none">Rp120.000 / orang</span> · Kuota terbatas</div></div>
</div>''')

# 02 PROBLEM (formula-carousel elemen 02): keresahan yang dirasakan audiens, nada lembut
BOKEH = '<div style="position:absolute;left:603px;top:17px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle,#FF3B2F 0%,rgba(0,0,0,0) 70%);opacity:0.58"></div><div style="position:absolute;left:132px;top:127px;width:144px;height:144px;border-radius:50%;background:radial-gradient(circle,#FF3B2F 0%,rgba(0,0,0,0) 70%);opacity:0.87"></div><div style="position:absolute;left:379px;top:-41px;width:81px;height:81px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.70"></div><div style="position:absolute;left:432px;top:-14px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.57"></div><div style="position:absolute;left:193px;top:54px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.88"></div><div style="position:absolute;left:752px;top:-35px;width:98px;height:98px;border-radius:50%;background:radial-gradient(circle,#FF3B2F 0%,rgba(0,0,0,0) 70%);opacity:0.74"></div><div style="position:absolute;left:212px;top:88px;width:123px;height:123px;border-radius:50%;background:radial-gradient(circle,#FF5A36 0%,rgba(0,0,0,0) 70%);opacity:0.74"></div><div style="position:absolute;left:571px;top:226px;width:174px;height:174px;border-radius:50%;background:radial-gradient(circle,#FF5A36 0%,rgba(0,0,0,0) 70%);opacity:0.59"></div><div style="position:absolute;left:324px;top:130px;width:82px;height:82px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.80"></div><div style="position:absolute;left:62px;top:256px;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.79"></div><div style="position:absolute;left:815px;top:337px;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.75"></div><div style="position:absolute;left:868px;top:125px;width:108px;height:108px;border-radius:50%;background:radial-gradient(circle,#FF5A36 0%,rgba(0,0,0,0) 70%);opacity:0.83"></div><div style="position:absolute;left:439px;top:-19px;width:143px;height:143px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.73"></div><div style="position:absolute;left:643px;top:313px;width:127px;height:127px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.76"></div><div style="position:absolute;left:89px;top:0px;width:135px;height:135px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.61"></div><div style="position:absolute;left:640px;top:17px;width:189px;height:189px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.70"></div><div style="position:absolute;left:98px;top:331px;width:141px;height:141px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.83"></div><div style="position:absolute;left:582px;top:114px;width:158px;height:158px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.76"></div><div style="position:absolute;left:874px;top:-25px;width:177px;height:177px;border-radius:50%;background:radial-gradient(circle,#FF3B2F 0%,rgba(0,0,0,0) 70%);opacity:0.88"></div><div style="position:absolute;left:910px;top:296px;width:155px;height:155px;border-radius:50%;background:radial-gradient(circle,#FF3B2F 0%,rgba(0,0,0,0) 70%);opacity:0.57"></div><div style="position:absolute;left:574px;top:271px;width:143px;height:143px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.65"></div><div style="position:absolute;left:730px;top:394px;width:155px;height:155px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.56"></div><div style="position:absolute;left:885px;top:121px;width:91px;height:91px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.59"></div><div style="position:absolute;left:60px;top:51px;width:168px;height:168px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.60"></div><div style="position:absolute;left:447px;top:143px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.58"></div><div style="position:absolute;left:859px;top:145px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.86"></div><div style="position:absolute;left:821px;top:382px;width:140px;height:140px;border-radius:50%;background:radial-gradient(circle,#FFB347 0%,rgba(0,0,0,0) 70%);opacity:0.80"></div><div style="position:absolute;left:674px;top:289px;width:183px;height:183px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.89"></div><div style="position:absolute;left:249px;top:-18px;width:92px;height:92px;border-radius:50%;background:radial-gradient(circle,#FF5A36 0%,rgba(0,0,0,0) 70%);opacity:0.63"></div><div style="position:absolute;left:417px;top:-54px;width:132px;height:132px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.61"></div><div style="position:absolute;left:517px;top:-58px;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.74"></div><div style="position:absolute;left:592px;top:4px;width:158px;height:158px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.88"></div><div style="position:absolute;left:50px;top:173px;width:185px;height:185px;border-radius:50%;background:radial-gradient(circle,#FFF1D6 0%,rgba(0,0,0,0) 70%);opacity:0.69"></div><div style="position:absolute;left:757px;top:141px;width:83px;height:83px;border-radius:50%;background:radial-gradient(circle,#FF2A1F 0%,rgba(0,0,0,0) 70%);opacity:0.77"></div>'
masalah = ["Berjam-jam di jalan yang macet", "Riuh dan berdesakan di keramaian", "Tak sempat ngobrol dengan orang terdekat"]
lm = "".join(f'<div class="li" style="gap:20px;padding:20px 0"><div class="dot" style="background:#FF8A5C"></div><div class="t" style="font-size:34px">{m}</div></div>' for m in masalah)
S.append(f'''<div class="s" id="s02">
<div style="position:absolute;left:0;top:0;width:1080px;height:520px;filter:blur(6px)">{BOKEH}</div>
<div class="veil" style="left:0;top:0;width:1080px;height:560px;background:linear-gradient(180deg,rgba(34,22,15,.1) 0%,rgba(34,22,15,.45) 50%,#22160F 100%)"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:250px">
 <div class="kecil" style="font-size:24px">Pernah begini?</div>
 <div class="cap" style="font-size:62px;margin-top:14px;line-height:1.08">Niatnya merayakan,</div>
 <div class="skrip" style="font-size:72px;line-height:1.08">malah habis di jalan</div></div>
<div style="position:absolute;left:72px;right:72px;top:560px">{lm}</div>
<div style="position:absolute;left:72px;right:72px;top:1000px">
 <div class="orn" style="justify-content:flex-start"><i style="width:70px"></i><b></b><i style="width:70px"></i></div>
 <div class="skrip" style="font-size:52px;margin-top:18px;line-height:1.15">Tahun ini, coba yang lebih pelan.</div></div>
{foot(2)}</div>''')

# 03 RANGKAIAN ACARA
acara = [("17.30", "Tamu datang", "Masuk area acara"),
         ("18.15", "Senja terakhir 2026", "Di bibir pantai"),
         ("18.30", "Waktu santai", "Foto bersama, jalan di pasir"),
         ("20.00", "Makan malam", "Prasmanan BBQ · api unggun dinyalakan"),
         ("21.00", "Ngobrol santai bareng", "Keluarga, teman, atau orang terkasih"),
         ("23.45", "Semua berkumpul", "Di bibir pantai"),
         ("00.00", "Hitung mundur 2027", "Kembang api dari tamu sendiri"),
         ("00.30", "Acara selesai", "")]
rows = "".join(f'<div class="li"><div class="j">{j}</div><div class="t">{t}' + (f'<small>{k}</small>' if k else '') + '</div></div>' for j, t, k in acara)
S.append(f'''<div class="s" id="s03">
{img(foto(MS / "07des-1807-afterglow-langit.jpg", 1080, 330, .5, .45), 0, 0, 1080, 330)}
<div class="veil" style="left:0;top:0;width:1080px;height:330px;background:linear-gradient(180deg,rgba(20,12,7,.15),rgba(34,22,15,.95))"></div>
<div class="sh" style="position:absolute;left:72px;right:72px;top:95px">
 <div class="kecil">Rangkaian acara · 31 Desember</div>
 <div class="cap" style="font-size:58px;margin-top:10px;line-height:1.05">Satu malam,</div><div class="skrip" style="font-size:64px;line-height:1.05">dari senja ke 2027</div></div>
<div style="position:absolute;left:72px;right:72px;top:335px">{rows}</div>
{foot(3)}</div>''')

# 04 NGOBROL SANTAI BARENG
poin = ["Tempat duduk berkelompok kecil", "Api unggun &amp; lampu hangat", "Boleh bawa snack &amp; minuman sendiri",
        "Tanpa pengeras suara, obrolan tetap hangat"]
lis = "".join(f'<div class="li" style="gap:18px;padding:16px 0"><div class="dot"></div><div class="t">{p}</div></div>' for p in poin)
S.append(f'''<div class="s" id="s04">
{img(foto(MP / "12-taman-kelapa-menuju-pantai.jpg", 500, 1266, .55, .5), 0, 0, 500, 1266)}
<div class="garis" style="left:500px;top:0;width:1.5px;height:1266px"></div>
<div style="position:absolute;left:556px;right:56px;top:110px">
 <div class="kecil">Inti malam ini · 21.00</div>
 <div class="cap" style="font-size:56px;margin-top:16px;line-height:1.1">Ngobrol<br>santai bareng</div>
 <div class="skrip" style="font-size:44px;line-height:1.15;margin-top:8px">keluarga, teman, atau orang terkasih</div>
 <div style="margin:30px 0 14px;justify-content:flex-start" class="orn"><i style="width:60px"></i><b></b><i style="width:60px"></i></div>
 {lis}</div>
{foot(4)}</div>''')


# 05 SUDAH TERMASUK (harga dari pemilik: Rp120.000/orang)
termasuk = ["Masuk area acara", "Tempat duduk untuk ngobrol santai", "Makan malam prasmanan BBQ", "Api unggun",
            "Wi‑Fi &amp; toilet resort", "Parkir kendaraan", "Area aman kembang api sendiri, dijaga petugas"]
lt = "".join(f'<div class="li" style="gap:18px;padding:11px 0"><div class="dot"></div><div class="t">{p}</div></div>' for p in termasuk)
S.append(f'''<div class="s" id="s05">
{img(foto(MP / "18-kelapa-dan-bintang.jpg", 968, 380, .5, .45), 56, 56, 968, 380, "outline:1.5px solid rgba(233,184,114,.7);outline-offset:-1px")}
<div style="position:absolute;left:72px;right:72px;top:476px">
 <div class="kecil">Tiket malam tahun baru</div>
 <div style="display:flex;align-items:baseline;gap:18px;margin-top:8px"><div class="cap" style="font-size:72px;text-transform:none">Rp120.000</div><div class="skrip" style="font-size:48px">/ orang</div></div>
 <div class="kecil" style="margin-top:22px;color:#F4E6D2">Sudah termasuk</div>
 <div style="margin-top:6px">{lt}</div></div>
<div class="kecil" style="position:absolute;left:72px;bottom:110px;font-size:18px;color:#D9C6B0">Boleh bawa snack &amp; minuman · Belum termasuk kamar</div>
{foot(5)}</div>''')

# 06 PILIH TEMPAT NGOBROLMU
tempat = [(foto(MP / "17-tepi-pantai-lampu-gantung.jpg", 300, 600, .5, .6), "Meja tepi pantai"),
          (foto(MP / "20-gazebo-berlampu-kelapa.jpg", 300, 600, .5, .6), "Gazebo"),
          (foto(MP / "09-lilin-di-meja.jpg", 300, 600, .5, .6), "Sudut lilin")]
kol = "".join(img(src, 72 + k * 328, 400, 300, 560, "outline:1.5px solid rgba(233,184,114,.7);outline-offset:-1px") +
              f'<div class="cap" style="position:absolute;left:{72 + k * 328}px;width:300px;top:985px;text-align:center;font-size:30px">{t}</div>'
              for k, (src, t) in enumerate(tempat))
S.append(f'''<div class="s" id="s06">
<div style="position:absolute;left:72px;right:72px;top:110px">
 <div class="kecil">Saat memesan</div>
 <div class="cap" style="font-size:58px;margin-top:10px;line-height:1.05">Pilih tempat</div>
 <div class="skrip" style="font-size:64px;line-height:1.05">ngobrolmu malam itu</div></div>
{kol}
<div class="isi" style="position:absolute;left:72px;right:72px;top:1065px;text-align:center;color:#D9C6B0">Selama tempat masih tersedia</div>
{foot(6)}</div>''')

# 07 KETENTUAN
aturan = ["<b>Kuota terbatas.</b> Pesan via WA " + WA + ".",
          "<b>DP 50%</b>, pelunasan paling lambat <b>28 Desember 2026</b>.",
          "Pembatalan oleh tamu: <b>tidak ada refund</b>.",
          "Dibatalkan panitia (cuaca buruk, dll.): <b>refund penuh</b>, paling lambat 1 minggu.",
          "Hujan ringan: acara pindah ke Bajoy Beach Resto.",
          "Boleh bawa kembang api sendiri, dinyalakan di area yang ditentukan petugas.",
          "Acara 17.30–00.30 WITA, malam 31 Desember 2026."]
la = "".join(f'<div class="li" style="padding:15px 0"><div class="j" style="width:60px;font-size:40px">{k + 1}</div><div class="t">{t}</div></div>' for k, t in enumerate(aturan))
S.append(f'''<div class="s" id="s07" style="background:#FBF4EC;color:#5A3E31">
<style>#s07 .li{{border-color:rgba(166,124,100,.35)}} #s07 .li .t b{{color:#C0592C;font-weight:700}} #s07 .li .j{{color:#C0592C}} #s07 .foot{{color:#A67C64;border-color:rgba(166,124,100,.45)}}</style>
<div style="position:absolute;left:72px;right:72px;top:84px">
 <div class="kecil" style="color:#A67C64">Sebelum memesan</div>
 <div class="cap" style="font-size:62px;color:#5A3E31;margin-top:10px">Ketentuan</div>
 <div style="margin-top:20px">{la}</div></div>
{foot(7)}</div>''')

# 08 CTA
WA_SVG = '<svg viewBox="0 0 32 32" fill="#FBF4EC"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7a.6.6 0 0 0 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
cta_src = foto(MS / "11des-1809-kelapa-merah-muda.jpg", 1080, 1350, .5, .5)
REG[cta_src] = ("mentah/2026-12-senja-minggu-lalu/11des-1809-kelapa-merah-muda.jpg", .5, .5)
S.append(f'''<div class="s" id="s08" style="background:transparent"><img class="bg" src="{cta_src}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover" alt="">
<div class="veil" style="inset:0;background:linear-gradient(180deg,rgba(20,12,7,.55) 0%,rgba(20,12,7,.15) 30%,rgba(20,12,7,0) 45%,rgba(20,12,7,.6) 66%,rgba(20,12,7,.92) 82%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:110px;text-align:center">
 <div class="cap" style="font-size:60px">Senja terakhir 2026,</div>
 <div class="skrip" style="font-size:86px;line-height:1.05">kita lewati bersama?</div></div>
<div class="sh" style="position:absolute;left:0;right:0;top:770px;text-align:center">
 <img src="../../../assets/logo-sunari-color-dark.png" style="width:240px;height:auto;filter:drop-shadow(0 2px 10px rgba(0,0,0,.55))" alt="SunaRi Beach Resort Selayar">
 <div style="margin-top:14px">{ORN}</div>
 <div class="isi" style="margin:22px 0 26px">Simpan untuk liburanmu · Tag orang yang mau kamu ajak</div>
 <div class="wa">{WA_SVG}WhatsApp {WA}</div>
 <div class="kecil" style="margin-top:26px;font-size:20px">Kuota terbatas · Pesan &amp; lunasi sampai 28 Des 2026</div></div>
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
