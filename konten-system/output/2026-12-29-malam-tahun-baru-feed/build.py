"""Malam tahun baru 31 Des 2026: carousel feed 9 slide (1080x1350) + story 7 frame (1080x1920).
Konsep: satu malam, jam demi jam. Foto asli SunaRi.
Jalankan dari konten-system/: python3 output/2026-12-29-malam-tahun-baru-feed/build.py
Hasil: ig/ di folder ini (feed) dan di ../2026-12-29-malam-tahun-baru-story (story).
"""
import io, os, pathlib, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

A = KS.parent / "assets"
P, M, B = A / "photos", KS / "mentah/2026-12-senja-minggu-lalu", KS / "mentah/2026-12-bbq-ikan"
W = "16,12,14"
UKURAN = {"feed": (1080, 1350), "story": (1080, 1920)}

ACARA = [("20.00", "Kumpul & persiapan", "Musik santai, BBQ mulai disiapkan"),
         ("20.30", "Makan malam & BBQ", "Prasmanan sambil ngobrol bebas"),
         ("21.45", "Santai & hiburan ringan", "Karaoke dan foto-foto"),
         ("23.00", "Ngobrol & refleksi", "Cerita 2026 dan harapan untuk 2027"),
         ("23.45", "Hitung mundur", "Bersama-sama menuju pukul 00.00"),
         ("00.00", "Kembang api & doa singkat", "Kembang api dibawa sendiri oleh tamu")]
ATURAN = [("Reservasi dulu", "Lewat WhatsApp sebelum datang"),
          ("Kembang api bawa sendiri", "Panitia tidak menyediakan kembang api"),
          ("Nyalakan di area khusus", "Selalu didampingi tim kami"),
          ("Dampingi anak-anak", "Terutama dekat laut dan panggangan"),
          ("Tidak berenang malam hari", "Nikmati laut dari tepi pantai"),
          ("Jaga pantai tetap bersih", "Buang sampah pada tempatnya")]


def jam(angka, judul, teks):
    return "foto", f'<div class="num">{angka}</div><div class="bw"><h1>{judul}</h1><p>{teks}</p></div>'


def daftar(judul, isi):
    return "krem", f'<div class="kj"><h1>{judul}</h1></div><div class="ls">{isi}</div>'


baris = "".join(f'<div class="b"><b>{j}</b><div><h3>{a}</h3><p>{k}</p></div></div>' for j, a, k in ACARA)
aturan = "".join(f'<div class="b r"><b>{i}</b><div><h3>{a}</h3><p>{k}</p></div></div>' for i, (a, k) in enumerate(ATURAN, 1))

# kunci: (foto, fokus feed, fokus story, (jenis, isi))
SLIDE = {
    "hook": (M / "09des-1829-blue-hour-gazebo.jpg", (.62, .5), (.62, .5),
             jam("31.12", "Malam terakhir 2026,<br><em>kamu di mana?</em>", "Kamis malam di tepi pantai SunaRi, Selayar.")),
    "20.00": (P / "malam/08-jalan-setapak-gazebo-2.jpg", (.5, .55), (.5, .5),
              jam("20.00", "Ikuti lampunya,<br><em>kami sudah menunggu</em>", "Musik santai, BBQ mulai disiapkan.")),
    "20.30": (B / "29des-bakar-ikan-dekat-lampu.webp", (.5, .72), (.5, .5),
              jam("20.30", "Ikan di atas arang,<br><em>piring di tangan</em>", "Makan malam prasmanan & BBQ.")),
    "21.45": (P / "malam/17-tepi-pantai-lampu-gantung.jpg", (.6, .5), (.62, .5),
              jam("21.45", "Satu lagu lagi,<br><em>satu foto lagi</em>", "Karaoke dan foto-foto di bawah lampu.")),
    "23.00": (P / "resto/05-makan-malam-taman.jpg", (.5, .55), (.45, .5),
              jam("23.00", "Satu cerita dari 2026,<br><em>satu harapan untuk 2027</em>", "Ngobrol santai menjelang hitung mundur.")),
    "00.00": (P / "malam/02-bangunan-utama-malam.jpg", (.5, .45), (.5, .5),
              jam("00.00", "Bawa kembang apimu,<br><em>nyalakan bersama</em>", "Kembang api tidak disediakan panitia.<br>Bawa sendiri, nyalakan di area khusus.")),
    "acara": (P / "malam/20-gazebo-berlampu-kelapa.jpg", (.3, .5), (.3, .5), daftar("Satu malam, <em>enam momen</em>", baris)),
    "aturan": (P / "resto/04-resto-malam-pohon-kelapa.jpg", (.5, .62), (.5, .62), daftar("Biar nyaman <em>untuk semua</em>", aturan)),
    "cta": (P / "malam/18-kelapa-dan-bintang.jpg", (.8, .5), (.8, .5), ("cta",
            f'<div class="c"><img src="{(A / "logo-sunari-color-dark.png").as_uri()}"><div class="num">2027</div>'
            '<h1><em>Sambut bersama kami</em></h1><div class="h">Rp 120.000 <span>per orang</span></div>'
            '<p>Terbuka untuk umum, <b>wajib reservasi</b>.<br>Simpan tanggalnya, tag orang yang mau kamu ajak.</p>'
            '<div class="w">WhatsApp 0821-8903-3044</div></div>')),
}
POTONG_STORY = {"20.30": (100, 1280, 1900, 4480)}  # potongan khusus story: fokus ke ikan
SUSUNAN = {"feed": list(SLIDE), "story": ["hook", "20.30", "21.45", "00.00", "acara", "aturan", "cta"]}

CSS = """
.g{position:absolute;inset:0}
.num{font-family:var(--font-judul);font-variant-numeric:lining-nums;font-size:374px;line-height:.8;letter-spacing:-.045em;color:#FDB15D;text-align:center;white-space:nowrap}
body>.num{position:absolute;left:0;right:0;top:var(--atas)}
.bw{position:absolute;left:80px;right:80px;bottom:var(--bawah)}
h1{font-size:82px;line-height:1.12}h1 em{color:#E6C89B}
.bw p{font-size:37px;line-height:1.4;margin-top:22px}
/* garis malam: tersambung dari slide ke slide, terisi sampai slide ini */
.gr{position:absolute;left:0;right:0;bottom:62px;height:3px;background:rgba(251,244,236,.3)}
.gr i{position:absolute;left:0;top:0;height:3px;background:#FDB15D}
.gr b{position:absolute;top:-9px;width:21px;height:21px;border-radius:50%;background:#FF8A5C;margin-left:-10px}
.krem .gr{background:rgba(90,62,49,.22)}.krem .gr i{background:#A67C64}
/* slide daftar */
.krem{background:#FBF4EC}
.kj{position:absolute;left:80px;right:80px;top:0;height:var(--pita);display:flex;align-items:flex-end;padding-bottom:34px}
.kj h1{font-size:78px}
.ls{position:absolute;left:80px;right:80px;top:calc(var(--pita) + 44px);color:#5A3E31}
.b{display:grid;grid-template-columns:200px 1fr;align-items:center;height:var(--br);border-top:2px solid rgba(166,124,100,.28)}
.b:first-child{border-top:0}.b.r{grid-template-columns:104px 1fr}
.b>b{font-family:var(--font-judul);font-weight:400;font-size:66px;line-height:1;font-variant-numeric:lining-nums;color:#A67C64}
.b:last-child:not(.r)>b{color:#C9502A}
h3{font-size:39px;font-weight:600;line-height:1.2}.b p{font-size:31px;line-height:1.3;margin-top:5px;text-shadow:none}
/* ajakan */
.c{position:absolute;left:60px;right:60px;top:var(--ct);text-align:center}.c img{width:330px;margin-bottom:40px}
.c .num{font-size:330px}.c h1{font-size:76px;margin-top:34px}
.h{font-family:var(--font-judul);font-size:76px;font-variant-numeric:lining-nums;margin-top:30px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.h span{font-family:var(--font-isi);font-size:40px}.c p{font-size:34px;line-height:1.45;margin:18px 0 38px}
.w{display:inline-block;background:#FF8A5C;color:#5A3E31;font-weight:700;font-size:42px;padding:26px 56px;border-radius:60px}
"""
VAR = {"feed": "--atas:86px;--bawah:124px;--pita:330px;--br:144px;--ct:84px",
       "story": "--atas:270px;--bawah:370px;--pita:560px;--br:152px;--ct:300px"}
GELAP = {"foto": f"linear-gradient(180deg,rgba({W},.62) 0%,rgba({W},.4) 24%,rgba({W},0) 42%),"
                 f"linear-gradient(0deg,rgba({W},.9) 0%,rgba({W},.74) 26%,rgba({W},0) 52%)",
         "cta": f"linear-gradient(rgba({W},.6),rgba({W},.6))"}


def render(pg, tmp, fmt, keluar):
    w, h = UKURAN[fmt]
    pita = 330 if fmt == "feed" else 560
    keluar.mkdir(parents=True, exist_ok=True)
    pg.set_viewport_size({"width": w, "height": h})
    n = len(SUSUNAN[fmt])
    for i, kunci in enumerate(SUSUNAN[fmt], 1):
        src, ff, fs, (jenis, isi) = SLIDE[kunci]
        krem = jenis == "krem"
        g = (f'top:0;bottom:auto;height:{pita}px;background:linear-gradient(0deg,rgba({W},.78),rgba({W},.15))' if krem
             else f'background:{GELAP[jenis]}')
        if kunci == "20.30":  # samarkan kotak & karung di belakang panggangan
            g = g.replace("background:", f"background:linear-gradient(180deg,rgba({W},.88) 0%,rgba({W},.72) 22%,rgba({W},0) 36%),")
        if fmt == "feed":
            x = 540 if 1 < i < n else (80 if i == 1 else 1000)
            isi += f'<div class="gr"><i style="width:{x}px"></i><b style="left:{x}px"></b></div>'
        f = pathlib.Path(tmp) / f"{fmt}{i}.html"
        f.write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><link rel="stylesheet" href="{(KS / "template/gaya.css").as_uri()}">'
                     f'<style>:root{{--w:{w}px;--h:{h}px;{VAR[fmt]}}}{CSS}html,body{{background:transparent!important}}</style>'
                     f'<body class="{jenis}"><div class="g" style="{g}"></div>{isi}</body></html>', encoding="utf-8")
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready")
        lebih = pg.evaluate("[...document.querySelectorAll('h1,h3,p,.num,.h')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)")
        if lebih: print("MELEBAR", kunci, lebih)
        lapis = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA").resize((w, h), Image.LANCZOS)
        im = warna.buka_srgb(src)
        if fmt == "story" and kunci in POTONG_STORY: im = im.crop(POTONG_STORY[kunci])
        foto = warna.pertajam(warna.perkecil(im, (w, pita if krem else h), ff if fmt == "feed" else fs), .6)
        dasar = Image.new("RGBA", (w, h), "#FBF4EC"); dasar.paste(foto, (0, 0))
        warna.simpan(Image.alpha_composite(dasar, lapis).convert("RGB"), keluar / f"{i:02d}.jpg")


with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
    br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--force-color-profile=srgb"])
    pg = br.new_page(device_scale_factor=2)
    render(pg, tmp, "feed", H / "ig")
    render(pg, tmp, "story", KS / "output/2026-12-29-malam-tahun-baru-story/ig")
    br.close()
