"""Story 1 slide api unggun (foto asli 31 Des 2026, 18.21). Dari konten-system/: python3 <folder>/build.py && node <folder>/render.js"""
import sys
from pathlib import Path
from PIL import Image, ImageOps
H = Path(__file__).resolve().parent; K = H.parents[1]; sys.path.insert(0, str(K / "scripts"))
from edit_foto import PRESET, koreksi
from warna import ke_srgb, simpan
im = Image.open(K / "mentah/2026-12-api-unggun-tahun-baru/31des-1821-kayu-api-unggun-senja.jpg")
im = ke_srgb(ImageOps.exif_transpose(im).convert("RGB"), im.info.get("icc_profile"))
simpan(koreksi(ImageOps.fit(im, (2160, 3840), Image.LANCZOS), PRESET["sunset"], .5), H / "edit/foto.jpg")
f = "../../brand/fonts/montserrat-latin-"
css = "".join(f"@font-face{{font-family:MS;font-weight:{w};src:url({f}{w}-normal.woff2)}}" for w in (500, 600, 700)) + """
@font-face{font-family:PO;src:url(../2026-12-31-malam-tahun-baru-kamar-countdown/font/poiret-one-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;color:#FFF3E2;font-family:MS;font-weight:500}
.bg,.v{position:absolute;inset:0;width:1080px;height:1920px}
.t{position:absolute;left:72px;white-space:nowrap;text-shadow:0 2px 14px rgba(25,10,10,.7),0 0 3px rgba(25,10,10,.4)}
.po{font-family:PO;line-height:1.08;-webkit-text-stroke:2.6px currentColor}
"""
x = '''<img class="bg" src="edit/foto.jpg"><div class="v" style="background:radial-gradient(ellipse 760px 560px at 180px 420px,rgba(38,16,24,.74) 0%,rgba(38,16,24,.6) 45%,rgba(38,16,24,0) 100%),linear-gradient(180deg,rgba(30,14,24,.3) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 62%,rgba(12,6,10,.6) 74%,rgba(12,6,10,.75) 100%)"></div>
<div class="t" style="top:262px;font-weight:700;font-size:28px;letter-spacing:.16em;color:#FFD36E">MALAM INI DI SUNARI</div>
<div class="t po" style="top:312px;font-size:104px">Tinggal</div>
<div class="t po" style="top:420px;font-size:104px;color:#FFC65C">dinyalakan</div>
<div class="t" style="top:556px;font-size:32px;line-height:1.4">Kayunya sudah siap,<br>kamu sudah di jalan?</div>
<div class="t" style="top:1356px;font-weight:700;font-size:28px;letter-spacing:.16em;color:#FFD36E">API UNGGUN TAHUN BARU</div>
<div class="t po" style="top:1398px;font-size:92px">21.00 WITA</div>
<div class="t" style="top:1510px;font-size:31px">Musik / karaoke dan ngobrol santai</div>
<div class="t" style="top:1558px;font-weight:600;font-size:29px">Info: 0821-8903-3044</div>'''
(H / "story.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><style>{css}</style><body><div class="s" id="s01">{x}</div></body></html>')
