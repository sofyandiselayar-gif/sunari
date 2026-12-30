"""Satu story ringkas malam tahun baru (1080x1920). Mesin gambar dari build.py versi feed.
Jalankan dari konten-system/: python3 output/2026-12-30-malam-tahun-baru-1-slide/build.py
"""
import importlib.util, os, pathlib, tempfile
from playwright.sync_api import sync_playwright

H = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("mtb", H.parent / "2026-12-29-malam-tahun-baru-feed/build.py")
b = importlib.util.module_from_spec(sp); sp.loader.exec_module(b); b.HIASAN = False
W = b.W
api = ('<g opacity=".6">' + b.ledakan(540, 625, 470, 40, b.EMAS, 1, lapis=((1, 1), (.72, .6)), batas=.03) + "</g>" + b.ledakan(115, 215, 160, 18, b.KORAL, 2, tebal=2.8)
       + b.ledakan(965, 205, 145, 18, b.KRIM, 3, tebal=2.6))
acara = "".join(f'<div class="{k}"><b>{j}</b><span>{a}</span></div>' for j, a, k in (
    ("18.15", "Sunset, boleh datang awal", "s"), ("20.00", "Kumpul &amp; musik santai", ""), ("20.30", "Prasmanan &amp; BBQ", ""),
    ("21.45", "Karaoke &amp; foto-foto", ""), ("23.00", "Ngobrol &amp; refleksi", ""), ("23.45", "Hitung mundur &amp; doa", "")))
src = b.M / "09des-1829-blue-hour-gazebo.jpg"
w, h = b.warna.buka_srgb(src).size  # sudah tegak sesuai EXIF
b.SLIDE = {"satu": (src, (.5, .5), (.5, .5), ("satu",
    f'<svg class="api" viewBox="0 0 1080 1920">{api}</svg><div class="tt"><p class="tg">Kamis, 31 Desember 2026</p><h1>Malam Tahun Baru</h1><div class="num">2027</div></div>'
    f'<div class="bb"><p class="lk">di tepi pantai SunaRi, Selayar</p><div class="ac">{acara}</div>'
    '<div class="h">Rp 120.000 <span>per orang</span></div><div class="w">Reservasi 0821-8903-3044</div>'
    '<p class="ktn">Terbuka untuk umum, wajib reservasi.<br>Kembang api bawa sendiri.</p></div>'))}
b.SUSUNAN = {"story": ["satu"]}
b.POTONG_STORY = {"satu": (int(.12 * w), int(.2 * h), int(.92 * w), h)}  # potong supaya gazebo naik ke tengah
b.GELAP["satu"] = (f"linear-gradient(180deg,rgba({W},.6) 0%,rgba({W},.42) 30%,rgba({W},0) 38%,rgba({W},0) 40%,rgba({W},.84) 50%,rgba({W},.93) 100%)")
b.CSS += """
.tt{position:absolute;left:0;right:0;top:262px;text-align:center}
.tg{font-size:40px;font-weight:600;color:#FBF4EC}.tt h1{font-size:104px;line-height:1.15;margin-top:4px;text-shadow:0 0 30px rgba(16,12,14,.8)}
.tt .num{font-size:230px;color:#FDB15D;margin-top:22px;line-height:.85;text-shadow:0 0 34px rgba(16,12,14,.8)}
.bb{position:absolute;left:70px;right:70px;top:868px;text-align:center}
.lk{font-family:var(--font-judul);font-style:italic;font-size:46px;color:#E6C89B}
.ac{margin:22px auto 0;width:760px;text-align:left}
.ac div{display:grid;grid-template-columns:200px 1fr;align-items:center;height:63px}
.ac b{font-family:var(--font-judul);font-weight:400;font-variant-numeric:lining-nums tabular-nums;font-size:50px;color:#FBF4EC}
.ac span{font-size:37px;font-weight:500}.ac .s b,.ac .s span{color:#FF9E73}
.bb .h{font-size:88px;line-height:1.1;margin:16px 0 18px;color:#FDB15D}.bb .h span{color:#FBF4EC}
.bb .w{padding:22px 54px}.ktn{font-size:31px;line-height:1.4;margin-top:18px}
"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
    br = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None, args=["--force-color-profile=srgb"])
    b.render(br.new_page(device_scale_factor=2), tmp, "story", H / "ig"); br.close()
