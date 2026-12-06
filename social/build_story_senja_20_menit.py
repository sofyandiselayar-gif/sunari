"""5 story pendamping carousel "Dua Puluh Menit Senja di Pantai Sunari" (1080x1920, 9:16).
Seimbang: blok judul di tengah horizontal, tinggi sama (~790 px), ukuran teks sama; area aman atas 250 / bawah 350 / sisi kanan.
Run: python3 social/build_story_senja_20_menit.py && node social/render_ig.js social/story-senja-20-menit.html social/story-senja-20-menit
     python3 social/export_1080.py --tanggal senja-dua-puluh-menit social/story-senja-20-menit/*.png"""
import pathlib, glob, os
from ig_kit import page, img, LOGO_D, LOGO
H = pathlib.Path(__file__).parent
X = """<style>
.lgc{position:absolute;left:50%;top:262px;width:210px;transform:translateX(-50%);z-index:2}
.blk{position:absolute;left:50%;transform:translateX(-50%);top:var(--t,790px);width:max-content;max-width:900px;z-index:2;color:#FBF4EC;text-shadow:0 2px 16px rgba(40,24,14,.55)}
.blk .k{font-weight:600;font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:#FDB15D}
.blk .h{font-family:'Playfair Display',serif;font-size:84px;line-height:1.06;margin-top:16px}
.blk .h i{color:#FDB15D}
.blk .l{font-weight:500;font-size:30px;line-height:1.4;margin-top:22px;text-align:right}
.cr .blk{color:#5A3E31;text-shadow:none}.cr .blk .k{color:#A67C64}.cr .blk .h i{color:#A67C64}
.stk2{position:absolute;left:190px;right:190px;border:3px dashed rgba(251,244,236,.9);background:rgba(40,24,14,.22);display:flex;align-items:center;justify-content:center;text-align:center;font-weight:600;font-size:20px;letter-spacing:.22em;text-transform:uppercase;color:#FBF4EC;z-index:2}
.cr .stk2{border-color:rgba(166,124,100,.7);background:rgba(166,124,100,.08);color:#A67C64}
</style>"""
SH = "background:linear-gradient(180deg,rgba(40,24,14,.35) 0%,rgba(40,24,14,.15) 22%,rgba(30,18,10,.62) 38%,rgba(30,18,10,.62) 57%,rgba(40,24,14,.05) 70%,rgba(40,24,14,.25) 100%)"
def story(id, src, pos, k, h, l, stk=None, top=None, sh=None):
    s = f'<div class="stk2" style="top:{stk[0]}px;height:{stk[1]}px">{stk[2]}</div>' if stk else ""
    return f'''<div class="t s" id="{id}">{img(src, pos, "bg")}<div class="sh" style="{sh or SH}"></div><img class="lgc" src="{LOGO_D}" alt="">
  <div class="blk" style="{f'--t:{top}px' if top else ''}"><div class="k">{k}</div><div class="h">{h}</div><div class="l">{l}</div></div>{s}</div>'''
D = "senja-jernih/"
def src(n): return D + os.path.basename(glob.glob(str(H.parent / f"assets/photos/senja-jernih/{n}-*.jpg"))[0])
S = [story("story-senja-20-menit-1", src(145), "50% 50%",
           "Sore nanti di Pantai Sunari", 'Dua puluh menit<br><i>yang kami tunggu.</i>', "Ceritanya ada di feed."),
     f'''<div class="t s cr" id="story-senja-20-menit-2"><img class="lgc" src="{LOGO}" alt="">
  <div class="blk" style="--t:430px"><div class="k">Postingan baru</div><div class="h">Cerita sore<br><i>dari kami.</i></div><div class="l">Geser sampai meja terakhir.</div></div>
  <div class="stk2" style="top:820px;height:700px;left:200px;right:200px">Tempel postingan feed di sini</div></div>''',
     story("story-senja-20-menit-3", src(153), "50% 50%",
           "Pilih satu", 'Kamu duduk<br><i>di mana?</i>', "Di bawah payung atau di tepi air?", stk=(440, 250, "Stiker polling")),
     story("story-senja-20-menit-4", src(157), "50% 50%",
           "Pukul 17.55", 'Kopi hangat,<br><i>laut jingga.</i>', "Dua tamu di ujung meja enggan beranjak."),
     story("story-senja-20-menit-5", src(148), "50% 50%",
           "Untuk sore berikutnya", 'Satu meja<br><i>kami siapkan.</i>', "Tanyakan meja menghadap senja lewat WhatsApp.", stk=(440, 150, "Stiker tautan WhatsApp"))]
(H / "story-senja-20-menit.html").write_text(page(S).replace("</head>", X + "</head>", 1), encoding="utf-8")
print("ok", len(S))
