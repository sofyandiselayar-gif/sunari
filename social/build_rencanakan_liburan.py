"""Feed 4:5 + story 9:16 'Rencanakan Liburan Berikutnya' (gaya SunaRi: kicker + judul Playfair miring di atas, logo dan tagline di bawah).
Run: python3 social/build_rencanakan_liburan.py && node social/render_ig.js social/rencanakan-liburan.html social/rencanakan-liburan
     python3 social/export_1080.py --tanggal 2026-12-03 social/rencanakan-liburan/*.png"""
import pathlib
from ig_kit import page, img, LOGO_D
H = pathlib.Path(__file__).parent
# payung di tengah: tiang payung di x=760 px foto sumber, diperbesar 0,914x (tetap diperkecil dari sumber)
FOTO = "senja/154-payung-dan-kursi-kosong-menghadap-matahari-1751.jpg"
EXTRA = """<style>
.pc{position:absolute;left:0;right:0;text-align:center;color:#FBF4EC;z-index:2}
.pc .k{font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FDB15D;text-shadow:0 1px 10px rgba(40,24,14,.5)}
.pc .h{font-family:'Playfair Display',serif;font-size:var(--h,84px);line-height:1.06;margin-top:14px;text-shadow:0 2px 18px rgba(40,24,14,.5)}
.pc .h i{color:#FDB15D}
.pc .lg2{width:300px;display:block;margin:0 auto}
.pc .ln{display:flex;align-items:center;justify-content:center;gap:0;margin:20px auto 16px;width:560px}
.pc .ln b{flex:1;height:1px;background:rgba(251,244,236,.55)}
.pc .ln .dot{margin:0 16px}
.pc .tg{font-weight:600;font-size:22px;letter-spacing:.26em;text-transform:uppercase}
</style>"""
def poster(id, pos, story):
    top, bot = (290, 1570) if story else (44, 1296)
    sh = ("background:linear-gradient(180deg,rgba(40,24,14,.45) 0%,rgba(40,24,14,0) 30%,rgba(40,24,14,0) 52%,rgba(20,12,6,.6) 76%,rgba(20,12,6,.82) 100%)")
    return f'''<div class="t{' s' if story else ''}" id="{id}">{img(FOTO, "50% 50%", "bg", f"inset:auto;left:-154px;top:{pos}px;width:1234px;height:auto;object-fit:fill")}<div class="sh" style="{sh}"></div>
  <div class="pc" style="top:{top}px;{'' if story else '--h:72px'}"><div class="k">Rencanakan</div><div class="h">Liburan <i>berikutnya.</i></div></div>
  <div class="pc" style="bottom:{1920 - bot if story else 1350 - bot}px"><img class="lg2" src="{LOGO_D}" alt="">
    <div class="ln"><b></b><span class="dot"></span><b></b></div><div class="tg">Tempat senja pulang</div></div></div>'''
html = page([poster("rencanakan-liburan-feed", -389, False), poster("rencanakan-liburan-story", -91, True)])
(H / "rencanakan-liburan.html").write_text(html.replace("</head>", EXTRA + "</head>", 1), encoding="utf-8")
print("ok")
