"""Story IG + postingan foto TikTok "Sunset awal Desember" (20 slide, 1080x1920), desain foto penuh tanpa bingkai.
Foto sama dengan carousel feed, memakai crop 9:16 terbaik (graded/*__9x16.jpg, 1350x2400 dari file asli 4000 px).
Teks di zona aman atas (di bawah bilah IG/TikTok, di atas subjek); story punya footer, TikTok tidak (tertutup caption).
Run: python3 social/build_sunset_desember_916.py && node social/render_sunset_desember_916.js && python3 social/export_sunset_desember_916.py"""
import pathlib, sys
H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H))
from build_sunset_desember import SL, FONTS, WA, LOGO_D, G
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#222;font-family:Montserrat,sans-serif}
.t{position:relative;overflow:hidden;width:1080px;height:1920px;margin:20px auto;color:#FBF4EC}
.t>img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.gt{position:absolute;left:0;right:0;top:0;height:860px;background:linear-gradient(180deg,rgba(18,10,5,.72) 0%,rgba(18,10,5,.45) 50%,rgba(18,10,5,0) 100%)}
.gb{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(18,10,5,.6),rgba(18,10,5,0))}
.tx{position:absolute;left:76px;right:76px;top:262px;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.lg{position:absolute;right:72px;top:246px;width:170px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}
.k{font-weight:700;font-size:23px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D}
.h{font-family:'Playfair Display',serif;font-size:80px;line-height:1.06;margin-top:22px;max-width:900px}
.h em{color:#FDB15D}
.s{font-weight:500;font-size:30px;line-height:1.45;margin-top:18px;max-width:900px}
.ft{position:absolute;left:76px;right:76px;bottom:250px;display:flex;justify-content:space-between;font-weight:700;font-size:20px;letter-spacing:.28em;text-transform:uppercase;padding-top:18px;border-top:1.5px solid rgba(251,244,236,.45);text-shadow:0 2px 8px rgba(0,0,0,.5)}
.ft .x{letter-spacing:.1em;text-transform:none;color:#FDB15D}
.tiktok .ft{display:none}
.cv .h{font-size:100px}
.cv .tm{position:absolute;left:76px;top:1130px;text-shadow:0 2px 14px rgba(0,0,0,.5)}.cv .tm b{font-family:'Playfair Display',serif;font-weight:400;font-size:130px;line-height:1}
.cv .tm span{font-weight:700;font-size:24px;letter-spacing:.3em;margin-left:14px}
.cv .g{position:absolute;left:76px;top:1290px;text-shadow:0 2px 10px rgba(0,0,0,.5);font-weight:600;font-size:22px;letter-spacing:.36em;text-transform:uppercase}
.cta .dim{position:absolute;inset:0;background:rgba(18,10,5,.58)}
.cta .c{position:absolute;left:80px;right:80px;top:300px;text-align:center;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.cta .lg{position:static;display:block;width:300px;margin:0 auto 46px}
.cta .h{font-size:96px}
.cta .tp{margin-top:44px;border-top:1.5px solid rgba(251,244,236,.4)}
.cta .tp div{padding:22px 0;border-bottom:1.5px solid rgba(251,244,236,.4);font-weight:500;font-size:30px}
.cta .wa{margin-top:56px;font-weight:700;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#FDB15D}
.cta .wn{font-family:'Playfair Display',serif;font-size:66px;margin-top:10px}
"""
N = len(SL) + 2
def page(mode):
    geser = "Ketuk untuk ceritanya" if mode == "story" else "Geser untuk ceritanya"
    ft = lambda k: f'<div class="ft"><span>SunaRi · Selayar</span><span class="x">#sunarisunsetmoment</span><span>{k:02d} / {N:02d}</span></div>'
    T = [f'''<div class="t cv" id="v-01"><img class="bg" src="{G}senja__91-matahari-di-balik-awan__9x16.jpg" alt=""><div class="gt"></div><div class="gb"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="tx"><div class="k">Awal Desember</div>
  <div class="h">24 menit yang bikin orang <em>lupa pulang</em>.</div></div>
  <div class="tm"><b>17.58</b><span>WITA</span></div><div class="g">{geser} &nbsp;→</div>{ft(1)}</div>''']
    for k, (img, _, jam, t, sub) in enumerate(SL, 2):
        T.append(f'''<div class="t" id="v-{k:02d}"><img class="bg" src="{G}{img[:-4]}__9x16.jpg" alt=""><div class="gt"></div><div class="gb"></div>
  <img class="lg" src="{LOGO_D}" alt=""><div class="tx"><div class="k">{jam} WITA · 3 Desember</div><div class="h">{t}</div><div class="s">{sub.replace("-", "&#8209;")}</div></div>{ft(k)}</div>''')
    TIPS = ["Awal Desember, matahari terbenam sekitar 17.58 WITA", "Datang 30 menit lebih awal", "Tunggu 15 menit setelahnya, langit paling merah", "Kayak bisa disewa, ayunan raksasa gratis"]
    T.append(f'''<div class="t cta" id="v-{N:02d}"><img class="bg" src="{G}senja__116-teras-pagar-kelapa-senja__9x16.jpg" alt=""><div class="dim"></div>
  <div class="c"><img class="lg" src="{LOGO_D}" alt=""><div class="k">Senja Desember menunggu</div>
  <div class="h">Simpan untuk <em>liburanmu</em></div><div class="s" style="max-width:none">Tag orang yang mau kamu ajak ke sini.</div>
  <div class="tp">{"".join(f"<div>{x}</div>" for x in TIPS)}</div>
  <div class="wa">Info &amp; reservasi</div><div class="wn"><i>WhatsApp</i> {WA}</div></div>{ft(N)}</div>''')
    (H / f"sunset_desember_{mode}.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body class="{mode}">{"".join(T)}</body></html>')
for m in ("story", "tiktok"): page(m)
print(N)
