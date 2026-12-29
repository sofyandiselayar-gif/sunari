"""Story IG 5 frame (1080x1920) malam tahun baru 31 Des 2026, foto asli SunaRi.
Jalankan dari konten-system/: python3 output/2026-12-29-malam-tahun-baru-story/build.py
Zona aman: teks dijauhkan dari ±250 px atas dan ±340 px bawah.
"""
import io, os, pathlib, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

H = pathlib.Path(__file__).resolve().parent
KS = H.parents[1]
sys.path.insert(0, str(KS / "scripts"))
import warna

A = KS.parent / "assets"
W = "20,14,14"

FOTO = {1: (KS / "mentah/2026-12-senja-minggu-lalu/09des-1829-blue-hour-gazebo.jpg", (.62, .5)),
        2: (KS / "mentah/2026-12-bbq-ikan/29des-bakar-ikan-asap-pergola.jpg", (.5, .5)),
        3: (A / "photos/resto/04-resto-malam-pohon-kelapa.jpg", (.5, .5)),
        4: (A / "photos/malam/20-gazebo-berlampu-kelapa.jpg", (.3, .5)),
        5: (A / "photos/malam/18-kelapa-dan-bintang.jpg", (.8, .5))}

ACARA = [("20.00", "Kumpul & persiapan", "Musik santai, BBQ mulai disiapkan"),
         ("20.30", "Makan malam & BBQ", "Prasmanan sambil ngobrol bebas"),
         ("21.45", "Santai & hiburan ringan", "Karaoke dan foto-foto"),
         ("23.00", "Ngobrol & refleksi", "Cerita 2026 dan harapan untuk 2027"),
         ("23.45", "Hitung mundur", "Bersama-sama menuju pukul 00.00"),
         ("00.00", "Kembang api", "Selamat tahun baru, lalu doa singkat")]
baris = "".join(f'<div class="b"><b>{j}</b><i></i><div><h3>{a}</h3><p>{k}</p></div></div>' for j, a, k in ACARA)

ATURAN = [("Reservasi dulu", "Lewat WhatsApp sebelum datang"),
          ("Boleh bawa kembang api sendiri", "Nyalakan di area khusus, didampingi tim"),
          ("Dampingi anak-anak", "Terutama dekat laut dan panggangan"),
          ("Tidak berenang malam hari", "Nikmati laut dari tepi pantai"),
          ("Jaga pantai tetap bersih", "Buang sampah pada tempatnya")]
aturan = "".join(f'<div class="r"><b>{i}</b><div><h3>{a}</h3><p>{k}</p></div></div>' for i, (a, k) in enumerate(ATURAN, 1))

FRAME = {
 1: (f"linear-gradient(0deg,rgba({W},.55) 0%,rgba({W},.35) 45%,rgba({W},0) 60%)",
     '''<div class="t" style="top:1130px"><div class="k">Kamis, 31 Desember 2026 · SunaRi Selayar</div>
     <h1>Malam terakhir<br>2026, <em>kamu di mana?</em></h1></div>'''),
 2: (f"linear-gradient(180deg,rgba({W},.86) 0%,rgba({W},.78) 30%,rgba({W},.3) 44%,rgba({W},0) 56%)",
     '''<div class="t" style="top:280px"><div class="k">Mulai 20.00 WITA</div>
     <h1>BBQ dulu,<br><em>lanjut ngobrol santai</em></h1></div>'''),
 3: (f"linear-gradient(180deg,rgba({W},.62),rgba({W},.62) 74%,rgba({W},.1))",
     f'''<div class="t" style="top:270px"><div class="k">31 Desember · WITA</div>
     <h1 style="font-size:88px">Susunan <em>acara</em></h1><div class="d">{baris}</div></div>'''),
 4: (f"linear-gradient(180deg,rgba({W},.68),rgba({W},.68) 74%,rgba({W},.15))",
     f'''<div class="t" style="top:270px"><div class="k">Sebelum datang</div>
     <h1 style="font-size:88px">Biar nyaman<br><em>untuk semua</em></h1><div class="d">{aturan}</div></div>'''),
 5: (f"linear-gradient(180deg,rgba({W},.3) 0%,rgba({W},.62) 40%,rgba({W},.62) 75%,rgba({W},.35) 100%)",
     f'''<div class="t c" style="top:420px"><img src="{(A / 'logo-sunari-color-dark.png').as_uri()}">
     <h1>Sambut 2027<br><em>bersama kami</em></h1>
     <div class="h">Rp 120.000 <span>per orang</span></div>
     <p class="s">Terbuka untuk umum, <b>wajib reservasi</b>.<br>Ajak orang yang mau kamu temani<br>sampai kembang api menyala.</p>
     <div class="w">WhatsApp 0821-8903-3044</div></div>'''),
}
CSS = """
.g{position:absolute;inset:0}.t{position:absolute;left:80px;right:80px}
.k{font-size:32px;font-weight:600;margin-bottom:26px;color:#FDB15D;text-shadow:0 2px 10px rgba(0,0,0,.6)}
h1{font-size:98px;line-height:1.12;text-wrap:balance}h1 em{color:#E6C89B}
.d{margin-top:52px;position:relative}
.b{display:grid;grid-template-columns:172px 24px 1fr;column-gap:30px;height:182px;position:relative}
.b>b{font-family:var(--font-judul);font-weight:400;font-size:62px;line-height:1;font-variant-numeric:lining-nums tabular-nums;color:#E6C89B}
.b>i{width:20px;height:20px;border-radius:50%;background:#FBF4EC;margin:22px 0 0 2px;position:relative}
.b:not(:last-child)>i:after{content:"";position:absolute;left:9px;top:32px;width:2px;height:140px;background:rgba(251,244,236,.45)}
.b:last-child>i{background:#FF8A5C}
h3{font-size:42px;font-weight:600;line-height:1.2;margin-top:6px}.b p{font-size:33px;margin-top:8px;opacity:.92}
.r{display:grid;grid-template-columns:100px 1fr;height:176px}
.r>b{font-family:var(--font-judul);font-weight:400;font-size:76px;line-height:1;font-variant-numeric:lining-nums;color:#E6C89B}
.r p{font-size:33px;margin-top:8px;opacity:.92}
.c{text-align:center}.c img{width:430px;margin-bottom:56px}.c .s{font-size:40px;line-height:1.45;margin:26px 0 52px}
.h{font-family:var(--font-judul);font-size:72px;font-variant-numeric:lining-nums;margin-top:40px;text-shadow:0 2px 10px rgba(0,0,0,.5)}.h span{font-family:var(--font-isi);font-size:40px}
.w{display:inline-block;background:#FF8A5C;color:#5A3E31;font-weight:700;font-size:42px;padding:28px 56px;border-radius:60px}
"""
gaya = (KS / "template/gaya.css").as_uri()
(H / "ig").mkdir(exist_ok=True)
with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
    br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--force-color-profile=srgb"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
    for i, (g, isi) in FRAME.items():
        f = pathlib.Path(tmp) / f"{i}.html"
        f.write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><link rel="stylesheet" href="{gaya}"><style>'
                     f':root{{--w:1080px;--h:1920px}}{CSS}html,body{{background:transparent!important}}</style>'
                     f'<body><div class="g" style="background:{g}"></div>{isi}</body></html>', encoding="utf-8")
        pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready")
        lapis = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA").resize((1080, 1920), Image.LANCZOS)
        src, fokus = FOTO[i]
        dasar = warna.pertajam(warna.perkecil(warna.buka_srgb(src), (1080, 1920), fokus), .6).convert("RGBA")
        warna.simpan(Image.alpha_composite(dasar, lapis).convert("RGB"), H / "ig" / f"{i:02d}.jpg")
    br.close()
