"""Feed 4:5 + story 9:16 'Rencanakan Liburan Berikutnya' (gaya poster hotel: judul + skrip di atas, nama resort di bawah).
Run: python3 social/build_rencanakan_liburan.py && node social/render_ig.js social/rencanakan-liburan.html social/rencanakan-liburan
     python3 social/export_1080.py --tanggal 2026-12-03 social/rencanakan-liburan/*.png"""
import pathlib
from ig_kit import page, img
H = pathlib.Path(__file__).parent
FOTO = "senja/154-payung-dan-kursi-kosong-menghadap-matahari-1751.jpg"
EXTRA = """<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet"><style>
.pc{position:absolute;left:0;right:0;text-align:center;color:#FBF4EC;z-index:2}
.pc .up{font-family:'Playfair Display',serif;font-size:var(--up,46px);letter-spacing:.08em;text-transform:uppercase;text-shadow:0 2px 16px rgba(40,24,14,.55)}
.pc .sc{font-family:'Great Vibes',cursive;font-size:var(--sc,150px);line-height:.9;margin-top:-6px;color:#FBF4EC;text-shadow:0 3px 20px rgba(40,24,14,.5)}
.pc .di{font-family:'Playfair Display',serif;font-size:28px;letter-spacing:.12em}
.pc .nm{font-family:'Playfair Display',serif;font-size:54px;letter-spacing:.06em;color:#FDB15D;margin-top:2px}
.pc .orn{display:flex;align-items:center;justify-content:center;gap:16px;margin:12px auto 10px;width:620px}
.pc .orn i{flex:1;height:1.5px;background:linear-gradient(90deg,rgba(253,177,93,0),#FDB15D)}
.pc .orn i:last-child{background:linear-gradient(90deg,#FDB15D,rgba(253,177,93,0))}
.pc .orn b{width:14px;height:14px;transform:rotate(45deg);border:1.5px solid #FDB15D}
.pc .tg{font-weight:500;font-size:23px;letter-spacing:.22em;text-transform:uppercase}
</style>"""
def poster(id, pos, story):
    top, bot = (270, 1570) if story else (40, 1300)
    sh = ("background:linear-gradient(180deg,rgba(40,24,14,.45) 0%,rgba(40,24,14,0) 30%,rgba(40,24,14,0) 52%,rgba(20,12,6,.6) 76%,rgba(20,12,6,.82) 100%)")
    return f'''<div class="t{' s' if story else ''}" id="{id}">{img(FOTO, pos, "bg")}<div class="sh" style="{sh}"></div>
  <div class="pc" style="top:{top}px;{'' if story else '--up:40px;--sc:124px'}"><div class="up">Rencanakan liburan</div><div class="sc">Berikutnya</div></div>
  <div class="pc" style="top:auto;bottom:{1920 - bot if story else 1350 - bot}px"><div class="di">DI</div><div class="nm">SUNARI BEACH RESORT</div>
    <div class="orn"><i></i><b></b><i></i></div><div class="tg">Selayar · Tempat senja pulang</div></div></div>'''
html = page([poster("rencanakan-liburan-feed", "50% 56%", False), poster("rencanakan-liburan-story", "50% 50%", True)])
(H / "rencanakan-liburan.html").write_text(html.replace("</head>", EXTRA + "</head>", 1), encoding="utf-8")
print("ok")
