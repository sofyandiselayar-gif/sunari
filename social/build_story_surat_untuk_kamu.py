"""5 story pendamping carousel "Surat untuk Kamu" (1080x1920, 9:16).
Seimbang: blok judul di tengah horizontal, tinggi sama (~790 px), ukuran teks sama; area aman atas 250 / bawah 350 / sisi kanan.
Run: python3 social/build_story_surat_untuk_kamu.py && node social/render_ig.js social/story-surat-untuk-kamu.html social/story-surat-untuk-kamu
     python3 social/export_1080.py --tanggal surat-untuk-kamu social/story-surat-untuk-kamu/*.png"""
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
D = "surat-jernih/"
def src(n): return D + os.path.basename(glob.glob(str(H.parent / f"assets/photos/surat-jernih/{n}-*.jpg"))[0])
S = [story("story-surat-untuk-kamu-1", src(67), "50% 50%",
           "Ada surat untukmu", 'Untuk kamu<br><i>yang rindu cakrawala.</i>', "Bacanya di feed."),
     f'''<div class="t s cr" id="story-surat-untuk-kamu-2"><img class="lgc" src="{LOGO}" alt="">
  <div class="blk" style="--t:430px"><div class="k">Postingan baru</div><div class="h">Sepucuk surat<br><i>dari Pantai Sunari.</i></div><div class="l">Baca sampai akhir, ya.</div></div>
  <div class="stk2" style="top:820px;height:700px;left:200px;right:200px">Tempel postingan feed di sini</div></div>''',
     story("story-surat-untuk-kamu-3", src(104), "50% 50%",
           "Jujur saja", 'Kapan terakhir<br><i>lihat cakrawala?</i>', "Minggu lalu, atau sudah lupa?", stk=(440, 250, "Stiker polling")),
     story("story-surat-untuk-kamu-4", src(111), "50% 50%",
           "Sebenarnya", 'Duduk saja<br><i>sudah cukup.</i>', "Secangkir teh dan matahari yang turun perlahan."),
     story("story-surat-untuk-kamu-5", src(133), "50% 50%",
           "Salam hangat, dari kami", 'Pintu kami<br><i>selalu terbuka.</i>', "Balas surat kami lewat WhatsApp.", stk=(440, 150, "Stiker tautan WhatsApp"))]
(H / "story-surat-untuk-kamu.html").write_text(page(S).replace("</head>", X + "</head>", 1), encoding="utf-8")
print("ok", len(S))
