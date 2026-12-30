"""Malam tahun baru 31 Des 2026: carousel feed 9 slide (1080x1350) + story 7 frame (1080x1920).
Konsep: satu malam, jam demi jam. Foto asli SunaRi.
Jalankan dari konten-system/: python3 output/2026-12-29-malam-tahun-baru-feed/build.py
Tambahkan "feed" atau "story" untuk merender satu format saja.
Feed bersambung: foto melebur di sambungan, hiasan digambar pada satu panorama 9 x 1080 px.
Hasil: ig/ di folder ini (feed) dan di ../2026-12-29-malam-tahun-baru-story (story).
"""
import io, math, os, pathlib, random, sys, tempfile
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
         ("00.00", "Kembang api & doa singkat", "Bawa kembang apimu sendiri")]
ATURAN = [("Reservasi dulu", "Lewat WhatsApp sebelum datang"),
          ("Kembang api", "Bawa sendiri, panitia tidak menyediakan"),
          ("Nyalakan di area khusus", "Selalu didampingi tim kami"),
          ("Dampingi anak-anak", "Terutama dekat laut dan panggangan"),
          ("Tidak berenang malam", "Nikmati laut dari tepi pantai"),
          ("Jaga kebersihan", "Buang sampah pada tempatnya")]


def jam(angka, judul, teks):
    krim = ' krim' if angka in ("00.00", "18.15") else ""  # di depan kembang api emas
    return "foto", f'<div class="num{krim}">{angka}</div><div class="bw"><h1>{judul}</h1><p>{teks}</p></div>'


def ledakan(x, y, r, n, warna_, id_, lapis=((1, 1), (.66, .8), (.36, .6)), tebal=3.4, dalam=.13, batas=2):
    """Satu kembang api sebagai ilustrasi garis: garis melengkung turun, titik di ujung.
    batas: sin sudut terbesar yang digambar (0.1 = hanya mekar ke atas)."""
    rd, o = random.Random(id_), []
    for l, (skala, pudar) in enumerate(lapis):
        for i in range(n):
            a = 2 * math.pi * (i + l / 2) / n + rd.uniform(-.035, .035)
            if math.sin(a) > batas: continue
            R = r * skala * rd.uniform(.88, 1.04)
            c, d, jatuh = math.cos(a), math.sin(a), R * .11
            x1, y1, x2, y2 = c * r * dalam, d * r * dalam, c * R, d * R + jatuh
            o.append(f'<g opacity="{pudar}"><path d="M{x1:.1f},{y1:.1f}Q{c * R * .62:.1f},{d * R * .62:.1f} {x2:.1f},{y2:.1f}" stroke="url(#g{id_})" stroke-width="{tebal}"/>'
                     f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{tebal * (1.7 if i % 2 else 1.15):.1f}" fill="{warna_}"/></g>')
    return (f'<g transform="translate({x},{y})"><defs><radialGradient id="g{id_}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="{r}">'
            f'<stop offset=".12" stop-color="{warna_}" stop-opacity="0"/><stop offset="1" stop-color="{warna_}"/></radialGradient></defs>{"".join(o)}</g>')


EMAS, KORAL, KRIM = "#FDB15D", "#FF8A5C", "#FBF4EC"
# (x panorama, y, jari-jari, jumlah garis, warna, batas): kelipatan 1080 = tepat di sambungan
LEDAKAN = {"feed": [(555, 486, 500, 44, EMAS, .08), (140, 180, 165, 18, KORAL, 2), (1080, 140, 185, 20, KRIM, 2),
           (2160, 610, 165, 20, EMAS, 2), (3240, 120, 175, 20, KORAL, 2), (4320, 600, 160, 20, KRIM, 2),
           (5400, 640, 170, 20, KORAL, 2), (5932, 372, 480, 44, EMAS, .08), (6480, 150, 190, 22, KRIM, 2),
           (7560, 110, 215, 24, KRIM, 2), (8640, 150, 200, 22, KRIM, 2), (8640, 640, 150, 20, EMAS, 2), (9665, 215, 110, 16, KORAL, 2)],
           "story": [(555, 696, 500, 44, EMAS, .08), (140, 390, 165, 18, KORAL, 2), (1080, 350, 175, 20, KRIM, 2),
           (2160, 860, 170, 20, EMAS, 2), (3240, 300, 175, 20, KORAL, 2), (4320, 880, 165, 20, KRIM, 2),
           (5400, 300, 175, 20, EMAS, 2), (6480, 850, 175, 20, KORAL, 2), (7012, 556, 480, 44, EMAS, .08), (7560, 330, 190, 22, KRIM, 2),
           (8640, 320, 215, 24, KRIM, 2), (9720, 340, 190, 22, KRIM, 2), (9720, 860, 150, 20, EMAS, 2), (10700, 420, 120, 16, KORAL, 2)]}


def jejak_y(x):
    return 700 + 85 * math.sin(x / 1080 * 2.3 + .4) + 45 * math.sin(x / 1080 * 5.1)


def panorama(i, fmt="feed"):
    """Hiasan slide ke-i (mulai 0): potongan dari satu gambar panjang, jadi pasti menyambung."""
    rd, x0 = random.Random(2027), i * 1080
    api = "".join(ledakan(x, y, R, n, c, 10 + k, tebal=3.4 if R > 300 else 2.8, batas=b)
                  for k, (x, y, R, n, c, b) in enumerate(LEDAKAN[fmt]) if x + R * 1.2 > x0 and x - R * 1.2 < x0 + 1080)
    g, akhir = (0, 8640) if fmt == "feed" else (210, 9720)  # g = geser ke bawah, akhir = ujung jejak
    xs = range(560, akhir + 1, 20)
    ujung = lambda x: min(1, (x - 560) / 500, 1)
    titik = [(x, g + 486 + (jejak_y(x) - 486) * ujung(x) + (640 - jejak_y(x)) * max(0, (x - akhir + 500) / 500)) for x in xs]
    o = [f'<path d="M{" L".join(f"{x},{y:.1f}" for x, y in titik)}" stroke="{EMAS}" stroke-width="2.6" opacity=".85"/>']
    for x, y in titik:  # percikan yang jatuh dari jejak
        for _ in range(2):
            dx, dy, k = rd.uniform(-14, 14), abs(rd.gauss(0, 26)) - 8, rd.uniform(1.3, 4.2)
            o.append(f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="{k:.1f}" fill="{rd.choice((EMAS, EMAS, KRIM, KORAL))}" opacity="{rd.uniform(.45, 1):.2f}"/>')
    return f'<svg class="api" viewBox="{x0} 0 1080 1920">{"".join(o)}{api}</svg>'


def pembuka(y0, api=True):
    """Slide 1: titik pada 31.12 menjadi pusat kembang api. y0 = garis dasar angka."""
    api = "" if not api else (ledakan(555, y0 + 6, 500, 44, "#FDB15D", 1, batas=.08) + ledakan(140, y0 - 300, 165, 18, "#FF8A5C", 2, tebal=2.8)
           + ledakan(955, y0 - 335, 135, 16, "#FBF4EC", 3, tebal=2.4))
    return "buka", (f'<svg class="api" viewBox="0 0 {W0} 1920">{api}</svg><div class="num">31.12</div>'
                    '<div class="bw"><div class="ta">Malam Tahun Baru 2027</div><h1>Malam terakhir 2026,<br><em>kamu di mana?</em></h1>'
                    '<p>Kamis malam di tepi pantai SunaRi, Selayar.</p></div>')


W0 = 1080


def bulan(k, r=19):
    """Fase bulan: k = bagian yang terang (0-1)."""
    rx, sapu = r * abs(1 - 2 * k), 0 if k < .5 else 1
    return (f'<svg class="bl" viewBox="-24 -24 48 48"><circle r="{r}" fill="#FBF4EC" stroke="#C98A4B" stroke-width="2"/>'
            f'<path d="M0,-{r} A{r},{r} 0 0 1 0,{r} A{rx:.2f},{r} 0 0 {sapu} 0,-{r}" fill="#F0A04B"/></svg>')


IKON = {  # ikon garis 64x64
    "chat": '<path d="M12 14h40a5 5 0 0 1 5 5v22a5 5 0 0 1-5 5H29L17 56V46h-5a5 5 0 0 1-5-5V19a5 5 0 0 1 5-5z"/><path d="M23 30l7 7 12-13"/>',
    "api": '<path d="M10 56L34 30"/><path d="M41 23h.1M41 6v8M41 32v8M24 23h8M50 23h8M29 11l6 6M53 11l-6 6M53 35l-6-6"/>',
    "pin": '<path d="M32 58S14 40 14 25a18 18 0 0 1 36 0c0 15-18 33-18 33z"/><circle cx="32" cy="25" r="7"/>',
    "anak": '<circle cx="23" cy="13" r="7"/><path d="M11 56V34a12 12 0 0 1 24 0v8"/><circle cx="46" cy="30" r="5.5"/><path d="M37 56v-7a9 9 0 0 1 18 0v7"/>',
    "laut": '<path d="M43 8a13 13 0 1 0 11 19A11 11 0 0 1 43 8z"/><path d="M6 44q6.5-7 13 0t13 0 13 0 13 0M6 55q6.5-7 13 0t13 0 13 0 13 0"/>',
    "daun": '<path d="M54 10C26 8 10 22 12 48c26 4 42-10 42-38z"/><path d="M8 56C18 42 28 32 42 22"/>',
}
ikon = lambda k: f'<svg class="ik" viewBox="0 0 64 64">{IKON[k]}</svg>'


def kartu(kicker, judul, isi):
    return "kartu-l", (f'<div class="kt"><div class="bk"></div><div class="kk0">{kicker}</div><h1>{judul}</h1>{isi}</div>')


baris = '<div class="wk">' + "".join(
    f'<div class="b"><b>{j}</b>{bulan((n + 1) / 6)}<div><h3>{a}</h3><p>{k}</p></div></div>' for n, (j, a, k) in enumerate(ACARA)) + '</div><p class="aw">Boleh datang lebih awal untuk <b>sunset, sekitar 18.15</b></p>'
aturan = '<div class="gd">' + "".join(
    f'<div>{ikon(i)}<h3>{a}</h3><p>{k}</p></div>' for i, (a, k) in zip(("chat", "api", "pin", "anak", "laut", "daun"), ATURAN)) + '</div>'

# kunci: (foto, fokus feed, fokus story, (jenis, isi))
SLIDE = {
    "hook": (M / "09des-1829-blue-hour-gazebo.jpg", (.62, .5), (.62, .5),
             {"feed": pembuka(480, api=False), "story": pembuka(690, api=False)}),
    "18.15": (M / "09des-1802-matahari-besar.jpg", (.5, .5), (.5, .5),
              jam("18.15", "Boleh datang lebih awal,<br><em>sunset terakhir 2026</em>", "Nikmati senjanya dulu di Pantai Sunari.")),
    "20.00": (P / "malam/08-jalan-setapak-gazebo-2.jpg", (.5, .55), (.5, .5),
              jam("20.00", "Ikuti lampunya,<br><em>kami sudah menunggu</em>", "Musik santai, BBQ mulai disiapkan.")),
    "20.30": (B / "29des-bakar-ikan-dekat-lampu.webp", (.5, .72), (.5, .5),
              jam("20.30", "<span style=\"font-size:.94em;white-space:nowrap\">Ikan di atas pemanggang,</span><br><em>piring di tangan</em>", "Makan malam prasmanan & BBQ.")),
    "21.45": (P / "malam/17-tepi-pantai-lampu-gantung.jpg", (.6, .5), (.62, .5),
              jam("21.45", "Satu lagu lagi,<br><em>satu foto lagi</em>", "Karaoke dan foto-foto di bawah lampu.")),
    "23.00": (P / "resto/05-makan-malam-taman.jpg", (.5, .55), (.45, .5),
              jam("23.00", "Satu cerita dari 2026,<br><em>satu harapan untuk 2027</em>", "Ngobrol santai menjelang hitung mundur.")),
    "00.00": (P / "malam/02-bangunan-utama-malam.jpg", (.5, .45), (.5, .5),
              jam("00.00", "Bawa kembang apimu,<br><em>nyalakan bersama</em>", "Kembang api tidak disediakan panitia.<br>Bawa sendiri, nyalakan di area khusus.")),
    "acara": (M / "11des-1809-kelapa-merah-muda.jpg", (.5, .4), (.5, .5),
              kartu("Kamis, 31 Desember 2026", "Satu malam,<br><em>enam momen</em>", baris)),
    "aturan": (M / "07des-1807-afterglow-langit.jpg", (.5, .4), (.5, .5),
               kartu("Sebelum datang", "Biar nyaman<br><em>untuk semua</em>", aturan)),
    "cta": (P / "malam/18-kelapa-dan-bintang.jpg", (.8, .5), (.8, .5), ("cta",
            f'<div class="c"><img src="{(A / "logo-sunari-color-dark.png").as_uri()}"><div class="num">2027</div>'
            '<h1><em>Sambut bersama kami</em></h1><div class="h">Rp 120.000 <span>per orang</span></div>'
            '<p>Terbuka untuk umum, <b>wajib reservasi</b>.<br>Simpan tanggalnya, tag orang yang mau kamu ajak.</p>'
            '<div class="w">WhatsApp 0821-8903-3044</div></div>')),
}
POTONG_STORY = {"20.30": (100, 1280, 1900, 4480)}  # potongan khusus story: fokus ke ikan
SUSUNAN = {"feed": [k for k in SLIDE if k != "18.15"], "story": list(SLIDE)}
HIASAN = True  # kembang api & jejak percikan; dimatikan oleh build lain yang memakai modul ini

CSS = """
.g{position:absolute;inset:0}
.num{font-family:var(--font-judul);font-variant-numeric:lining-nums;font-size:374px;line-height:.8;letter-spacing:-.045em;color:#FDB15D;text-align:center;white-space:nowrap}
body>.num{position:absolute;left:0;right:0;top:var(--atas)}
.bw{position:absolute;left:80px;right:80px;bottom:var(--bawah)}
h1{font-size:82px;line-height:1.12}h1 em{color:#E6C89B}
.bw p{font-size:37px;line-height:1.4;margin-top:22px}
/* pembuka */
.api{position:absolute;left:0;top:0;width:1080px;height:1920px;fill:none;stroke-linecap:round}
.buka .num{top:var(--ab)}.buka .num,.num.krim{color:#FBF4EC;text-shadow:0 0 34px rgba(16,12,14,.75),0 0 10px rgba(16,12,14,.5)}
.ta{font-size:36px;font-weight:600;color:#FDB15D;margin-bottom:16px}
/* garis malam: tersambung dari slide ke slide, titik = posisi slide ini */
.gr{position:absolute;left:0;right:0;bottom:62px;height:3px;background:rgba(251,244,236,.3)}
.gr i{position:absolute;left:0;top:0;height:3px;background:#FDB15D}
.gr b{position:absolute;top:-9px;width:21px;height:21px;border-radius:50%;background:#FF8A5C;margin-left:-10px}
/* kartu undangan */
.kt{position:absolute;left:78px;right:78px;top:var(--kt);height:var(--kh);overflow:hidden;background:#FBF4EC;color:#5A3E31;text-align:center;
  border-radius:462px 462px 26px 26px/300px 300px 26px 26px;padding-top:var(--kp);box-shadow:0 18px 60px rgba(60,20,20,.28)}
.bk{position:absolute;inset:18px;border:2px solid #D9A978;border-radius:444px 444px 14px 14px/284px 284px 14px 14px}
.kk0{font-size:29px;font-weight:600;color:#8A5A3C}
.kt h1{font-size:80px;line-height:1.06;margin-top:14px;color:#5A3E31;text-shadow:none}.kt h1 em{color:#B5532C}
.kt h3{font-weight:600;line-height:1.22}.kt p{text-shadow:none;line-height:1.3;color:#6E5041}
.wk{position:relative;margin:var(--jl) 0 0 60px;text-align:left}
.wk:before{content:"";position:absolute;left:226px;top:calc(var(--br)/2);bottom:calc(var(--br)/2);width:2px;background:#D9A978}
.b{display:grid;grid-template-columns:172px 60px 1fr;column-gap:24px;align-items:center;height:var(--br);position:relative}
.b>b{font-family:var(--font-judul);font-weight:400;font-size:62px;line-height:1;text-align:right;font-variant-numeric:lining-nums tabular-nums;color:#8A5A3C;white-space:nowrap}
.bl{width:58px;height:58px;margin-left:2px}
.b h3{font-size:37px}.b p{font-size:29px;margin-top:3px}
.b:last-child>b{color:#B5532C}
.kt .aw{font-size:30px;margin-top:var(--aw);color:#8A5A3C}.aw b{color:#B5532C}
.gd{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:var(--jl) 52px 0;column-gap:20px}
.gd>div{height:var(--gh);display:flex;flex-direction:column;align-items:center}
.ik{width:84px;height:84px;fill:none;stroke:#C8622F;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;margin-bottom:14px}
.gd h3{font-size:32px;white-space:nowrap}.gd p{font-size:28px;margin-top:4px;max-width:360px;text-wrap:balance}
/* ajakan */
.c{position:absolute;left:60px;right:60px;top:var(--ct);text-align:center}.c img{width:330px;margin-bottom:40px}
.c .num{font-size:330px}.c h1{font-size:76px;margin-top:34px}
.h{font-family:var(--font-judul);font-size:76px;font-variant-numeric:lining-nums;margin-top:30px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.h span{font-family:var(--font-isi);font-size:40px}.c p{font-size:34px;line-height:1.45;margin:18px 0 38px}
.w{display:inline-block;background:#FF8A5C;color:#5A3E31;font-weight:700;font-size:42px;padding:26px 56px;border-radius:60px}
"""
VAR = {"feed": "--ab:200px;--atas:86px;--bawah:124px;--kt:62px;--kh:1176px;--kp:80px;--jl:14px;--br:122px;--aw:12px;--gh:252px;--ct:84px",
       "story": "--ab:410px;--atas:270px;--bawah:370px;--kt:256px;--kh:1310px;--kp:112px;--aw:14px;--jl:38px;--br:134px;--gh:286px;--ct:300px"}
GELAP = {"buka": f"linear-gradient(180deg,rgba({W},.72) 0%,rgba({W},.5) 32%,rgba({W},0) 50%),"
                 f"linear-gradient(0deg,rgba({W},.92) 0%,rgba({W},.76) 26%,rgba({W},0) 48%)",
         "foto": f"linear-gradient(180deg,rgba({W},.62) 0%,rgba({W},.4) 24%,rgba({W},0) 42%),"
                 f"linear-gradient(0deg,rgba({W},.9) 0%,rgba({W},.74) 26%,rgba({W},0) 52%)",
         "kartu-l": "none",
         "cta": f"linear-gradient(rgba({W},.6),rgba({W},.6))"}


def halaman(pg, tmp, fmt, jenis, isi):
    w, h = UKURAN[fmt]
    f = pathlib.Path(tmp) / "s.html"
    f.write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><link rel="stylesheet" href="{(KS / "template/gaya.css").as_uri()}">'
                 f'<style>:root{{--w:{w}px;--h:{h}px;{VAR[fmt]}}}{CSS}html,body{{background:transparent!important}}</style>'
                 f'<body class="{jenis}">{isi}</body></html>', encoding="utf-8")
    pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready")
    lebih = pg.evaluate("[...document.querySelectorAll('h1,h3,p,.num,.h')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.innerText)")
    if lebih: print("MELEBAR", lebih)
    return Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA").resize((w, h), Image.LANCZOS)


LEBUR = 130  # setengah lebar peleburan foto di sambungan feed


def render(pg, tmp, fmt, keluar):
    w, h = UKURAN[fmt]
    keluar.mkdir(parents=True, exist_ok=True)
    pg.set_viewport_size({"width": w, "height": h})
    n, m = len(SUSUNAN[fmt]), LEBUR if fmt == "feed" else 0
    pano, teks = Image.new("RGB", (w * n, h)), []
    landai = Image.linear_gradient("L").rotate(90).resize((2 * m, h)) if m else None
    for i, kunci in enumerate(SUSUNAN[fmt]):
        src, ff, fs, isi = SLIDE[kunci]
        jenis, isi = isi[fmt] if isinstance(isi, dict) else isi
        g = f'background:{GELAP[jenis]}'
        if kunci == "20.30":  # samarkan kotak & karung di belakang panggangan
            g = g.replace("background:", f"background:linear-gradient(180deg,rgba({W},.88) 0%,rgba({W},.72) 22%,rgba({W},0) 36%),")
        im = warna.buka_srgb(src)
        if fmt == "story" and kunci in POTONG_STORY: im = im.crop(POTONG_STORY[kunci])
        foto = warna.pertajam(warna.perkecil(im, (w + 2 * m, h), ff if fmt == "feed" else fs), .6).convert("RGBA")
        gelap = halaman(pg, tmp, fmt, jenis, f'<div class="g" style="{g}"></div>').resize(foto.size)
        foto = Image.alpha_composite(foto, gelap).convert("RGB")
        topeng = Image.new("L", foto.size, 255)
        if m and i: topeng.paste(landai, (0, 0))
        pano.paste(foto, (i * w - m, 0), topeng)
        if HIASAN: isi = panorama(i, fmt) + isi
        if fmt == "feed":
            x = 540 if 0 < i < n - 1 else (80 if i == 0 else 1000)
            isi += f'<div class="gr"><i style="width:{x if i == n - 1 else w}px"></i><b style="left:{x}px"></b></div>'
        teks.append(halaman(pg, tmp, fmt, jenis, isi))
    for i, lapis in enumerate(teks):
        dasar = pano.crop((i * w, 0, (i + 1) * w, h)).convert("RGBA")
        warna.simpan(Image.alpha_composite(dasar, lapis).convert("RGB"), keluar / f"{i + 1:02d}.jpg")


if __name__ == "__main__":
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
        br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--force-color-profile=srgb"])
        pg = br.new_page(device_scale_factor=2)
        for fmt, keluar in (("feed", H / "ig"), ("story", KS / "output/2026-12-29-malam-tahun-baru-story/ig")):
            if fmt in (sys.argv[1:] or UKURAN): render(pg, tmp, fmt, keluar)
        br.close()
