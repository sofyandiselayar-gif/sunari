"""Story promosi malam tahun baru (1080x1920). Memakai mesin gambar dari build.py versi feed.
Jalankan dari konten-system/: python3 output/2026-12-30-malam-tahun-baru-story-promo/build.py
Hasil: ig/01.jpg (H-1) ... ig/06.jpg, dan ig/01-hari-ini.jpg sebagai pengganti 01 pada 31 Desember.
"""
import importlib.util, os, pathlib, tempfile
from playwright.sync_api import sync_playwright

H = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("mtb", H.parent / "2026-12-29-malam-tahun-baru-feed/build.py")
b = importlib.util.module_from_spec(sp); sp.loader.exec_module(b); b.HIASAN = False
P, M, B, W, E, K, C = b.P, b.M, b.B, b.W, b.EMAS, b.KORAL, b.KRIM

svg = lambda isi: f'<svg class="api" viewBox="0 0 1080 1920">{isi}</svg>'
sudut = (b.ledakan(120, 330, 165, 18, K, 2, tebal=2.8) + b.ledakan(965, 300, 145, 18, C, 3, tebal=2.6))
api = svg(b.ledakan(540, 462, 400, 44, E, 1, batas=.02) + sudut)


def buka(kapan):
    return "promo", (api + f'<div class="at"><h1 class="xl">{kapan}<br><em>tahun baru</em></h1></div>'
                     '<div class="bw"><h1>Sudah tahu mau<br>ke mana?</h1><p>BBQ, karaoke, dan hitung mundur<br>di tepi pantai SunaRi, Selayar.</p></div>')


cek = '<svg viewBox="0 0 64 64"><path d="M10 34l15 15 29-33"/></svg>'
dapat = "".join(f'<div>{cek}<b>{t}</b></div>' for t in ("Makan malam prasmanan &amp; BBQ", "Karaoke dan foto-foto", "Ngobrol santai di tepi pantai", "Hitung mundur menuju 2027"))
langkah = "".join(f'<div class="l"><b>{n}</b><div><h3>{a}</h3><p>{k}</p></div></div>' for n, (a, k) in enumerate((
    ("Chat WhatsApp", "0821-8903-3044"), ("Kirim nama & jumlah orang", "Reservasi wajib sebelum datang"),
    ("Datang pukul 20.00 WITA", "Boleh lebih awal untuk sunset")), 1))

f = (.5, .5)
b.SLIDE = {
    "besok": (P / "resto/03-resto-malam.jpg", f, (.5, .5), buka("Besok malam")),
    "harga": (B / "29des-bakar-ikan-dekat-lampu.webp", f, (.5, .6), ("harga",
              f'<div class="hg"><p class="k">Rayakan malam tahun baru cuma</p><div class="rp">Rp 120.000</div><p class="k2">per orang</p><div class="ck">{dapat}</div></div>')),
    "senja": (M / "09des-1802-matahari-besar.jpg", f, (.5, .5), ("senja",
              '<div class="at"><p class="k">Boleh datang lebih awal</p><h1 class="lg">Sunset terakhir<br><em>di 2026</em></h1></div>'
              '<div class="bw"><h1>Sekitar 18.15 WITA</h1><p>Nikmati senjanya dulu di Pantai Sunari,<br>lalu lanjut BBQ dan hitung mundur.</p></div>')),
    "ajak": (P / "malam/20-gazebo-berlampu-kelapa.jpg", f, (.28, .5), ("foto",
             '<div class="at"><h1 class="lg">Lautnya dekat,<br><em>ikannya hangat</em></h1></div>'
             '<div class="bw"><h1>Tinggal ajak orang<br>yang kamu sayang</h1><p>Pasangan, keluarga, atau teman satu geng.</p></div>')),
    "cara": (M / "11des-1809-kelapa-merah-muda.jpg", f, f, b.kartu("Kamis, 31 Desember 2026", "Ikut itu<br><em>gampang</em>",
             f'<div class="ln">{langkah}</div><p class="ct">Mau main kembang api? Bawa sendiri ya,<br>panitia tidak menyediakan.</p>')),
    "cta": (P / "malam/03-resort-malam-a-frame.jpg", f, (.5, .5), ("promo",
            svg(sudut) + f'<div class="c"><img src="{(b.A / "logo-sunari-color-dark.png").as_uri()}"><h1 class="xl">Sampai ketemu<br><em>di 2027</em></h1>'
            '<p>Rp 120.000 per orang, <b>wajib reservasi</b>.<br>Chat sekarang, sebut mau datang berapa orang.</p><div class="w">Reservasi 0821-8903-3044</div></div>')),
    "hari-ini": (P / "resto/03-resto-malam.jpg", f, (.5, .5), buka("Malam ini")),
}
b.SUSUNAN = {"story": list(b.SLIDE)}
b.GELAP |= {"promo": f"linear-gradient(180deg,rgba({W},.6) 0%,rgba({W},.35) 40%,rgba({W},.1) 55%,rgba({W},.75) 72%,rgba({W},.85) 100%)",
            "senja": f"linear-gradient(180deg,rgba({W},.62) 0%,rgba({W},.45) 30%,rgba({W},0) 46%),linear-gradient(0deg,rgba({W},.9) 0%,rgba({W},.72) 28%,rgba({W},0) 46%)",
            "harga": f"linear-gradient(180deg,rgba({W},.84) 0%,rgba({W},.74) 58%,rgba({W},.3) 76%,rgba({W},.5) 100%)"}
b.CSS += """
.at{position:absolute;left:60px;right:60px;top:300px;text-align:center}
.xl{font-size:150px;line-height:1.04;text-shadow:0 0 34px rgba(16,12,14,.8)}.lg{font-size:118px;line-height:1.08}
.xl em,.lg em{color:#FDB15D}
.promo .bw,.foto .bw,.senja .bw{text-align:center}
.hg{position:absolute;left:60px;right:60px;top:330px;text-align:center}
.k{font-size:46px;font-weight:600}.k2{font-size:46px}
.rp{font-family:var(--font-judul);font-variant-numeric:lining-nums;font-size:192px;line-height:1.15;letter-spacing:-.03em;color:#FDB15D;white-space:nowrap}
.ck{margin:90px 0 0 60px;text-align:left}
.ck div{display:flex;align-items:center;gap:34px;margin-bottom:44px}.ck b{font-weight:600;font-size:44px;color:#FBF4EC}
.ck svg{width:58px;height:58px;flex:none;fill:none;stroke:#FF8A5C;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
.ln{margin:56px 0 0 92px;text-align:left}
.l{display:grid;grid-template-columns:130px 1fr;align-items:center;height:210px}
.l>b{font-family:var(--font-judul);font-weight:400;font-size:130px;line-height:1;color:#C8622F;font-variant-numeric:lining-nums}
.l h3{font-size:43px}.l p{font-size:35px;margin-top:6px}.ct{font-size:32px;margin-top:34px}
.promo .c h1{margin-top:20px;font-size:132px}.promo .c p{font-size:38px;margin:400px 0 40px}
"""
ig = H / "ig"
with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
    br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--force-color-profile=srgb"])
    b.render(br.new_page(device_scale_factor=2), tmp, "story", ig)
    br.close()
(ig / "07.jpg").replace(ig / "01-hari-ini.jpg")
