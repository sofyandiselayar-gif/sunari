"""Story kolase senja 9 Des 2026 (layout editorial: hero + latar + kartu 01-03), gaya SunaRi, 5 foto senja 121-125. Grading jernih.
Run: python3 social/build_story_kolase_9des.py && node social/render_story_kolase_9des.js && python3 social/export_story_kolase_9des.py"""
import pathlib, sys
D = pathlib.Path(__file__).resolve().parent; P = D.parent / "assets/photos"
sys.path.insert(0, str(D)); from sunari_grade import grade_jernih
F = {  # peran: (foto, rasio asli untuk grading tanpa potong)
 "hero": ("senja/125-kelapa-siluet-pergola-lampu-9des-1829.jpg", (9, 16)),
 "bg":   ("senja/121-matahari-pelepah-tamu-jalan-9des-1802.jpg", (9, 16)),
 "k1":   ("senja/124-kayak-pendayung-bawah-daun-9des-1814.jpg", (9, 16)),
 "k2":   ("senja/123-awan-jingga-kayak-kecil-pulau-9des-1814.jpg", (9, 16)),
 "k3":   ("senja/122-bingkai-dahan-tamu-meja-matahari-9des-1804.jpg", (4, 3)),
}
G = {}
for k, (src, r) in F.items():
    g = "graded/kolase9__" + k + ".png"; grade_jernih(P / src, warm=.4, ratio=r).save(P / g); G[k] = "../assets/photos/" + g
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;color:#FBF4EC;background:#1E0D03}
.abs{position:absolute}.cover{object-fit:cover;width:100%;height:100%;display:block}
.bg{left:0;top:0;width:1080px;height:1920px}.bgdim{left:0;top:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(30,13,3,.55),rgba(30,13,3,.62) 55%,rgba(30,13,3,.85))}
.hero{left:0;top:0;width:1080px;height:610px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.hero img{object-position:50% 50%}.herofade{left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(30,13,3,.6),rgba(30,13,3,0))}
.sh{text-shadow:0 2px 14px rgba(30,13,3,.8)}
.nav{top:92px;left:96px;right:96px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.18em;font-weight:500}
.nav span{padding:8px 22px;border:2px solid transparent;border-radius:30px}.nav .on{border-color:#FBF4EC;font-weight:700}
.ttl{right:0;top:430px;text-align:right}
.ttl h1{font-family:'Playfair Display',serif;font-weight:600;font-size:76px;line-height:1;padding:10px 96px 14px 40px;background:linear-gradient(90deg,rgba(253,177,93,0) 0,rgba(253,177,93,0) 40%,rgba(253,177,93,.92) 58%,#FDB15D)}
.ttl h1 i{font-weight:400;color:#1E0D03}.ttl h1 b{font-weight:600;color:#FBF4EC}
.ttl p{font-size:22px;letter-spacing:.3em;font-weight:500;margin:14px 96px 0 0}
.card{overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.55);border:1px solid rgba(251,244,236,.25)}
.num{font-family:Montserrat;font-weight:700;color:rgba(251,244,236,.28);line-height:1;letter-spacing:-.02em}
.pills{top:655px;right:96px;display:flex;gap:26px;font-size:22px;letter-spacing:.14em;font-weight:500}
.pills span{padding:6px 20px;border:2px solid transparent;border-radius:30px}.pills .on{border-color:#FBF4EC;font-weight:700}
.cred{top:728px;right:96px;font-size:23px;letter-spacing:.04em}.cred b{font-weight:700;font-style:italic;color:#FFE2B8}
.h2{font-family:'Playfair Display',serif;font-size:60px;line-height:1.02}.h2 b{font-weight:600}.h2 i{font-weight:400;color:#FFE2B8}
.tek{font-size:24px;letter-spacing:.02em;margin-top:14px;font-weight:400;opacity:.95}
.rule{left:96px;right:96px;top:1172px;height:2px;background:rgba(251,244,236,.75)}
.arr{width:48px;height:48px;border-radius:50%;background:rgba(251,244,236,.85);color:#5A3E31;font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center}
.cap{font-size:30px;font-weight:500;letter-spacing:.01em}
.bar{left:0;top:1704px;width:540px;height:50px;background:linear-gradient(90deg,#FDB15D,rgba(253,177,93,.9) 70%,rgba(253,177,93,0))}
.ft{left:0;right:0;top:1822px;text-align:center;font-size:24px;font-weight:300;letter-spacing:.04em}.ft b{font-weight:600}
.ft i{font-style:normal;display:inline-block;width:6px;height:6px;border-radius:50%;background:#FDB15D;margin:0 16px 5px}
"""
html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="s" id="s1">
<img class="abs bg cover" src="{G['bg']}" style="object-position:50% 70%" alt=""><div class="abs bgdim"></div>
<div class="abs hero"><img class="cover" src="{G['hero']}" alt=""><div class="abs herofade"></div></div>
<div class="abs nav sh"><span>PAGI</span><span>SIANG</span><span>SORE</span><span class="on">SENJA</span><span>MALAM</span></div>
<div class="abs ttl"><h1><b>Tempat senja</b> <i>pulang.</i></h1><p class="sh">SUNARI BEACH RESORT · SELAYAR</p></div>
<div class="abs card" style="left:96px;top:650px;width:356px;height:475px"><img class="cover" src="{G['k1']}" style="object-position:50% 62%" alt=""></div>
<div class="abs pills sh"><span class="on">IDE FOTO</span><span>KAYAK</span><span>SILUET</span></div>
<div class="abs cred sh">Lensa: <b>zoom 5x</b></div>
<div class="abs num" style="left:410px;top:780px;font-size:170px">01</div>
<div class="abs sh" style="left:484px;top:930px"><div class="h2"><b>Kayak di</b><br><i>bawah daun.</i></div><div class="tek">sisakan daun gelap di atas frame</div></div>
<img class="abs" src="../assets/logo-sunari-cream.png" style="left:800px;top:770px;width:200px" alt="">
<div class="abs rule"></div>
<div class="abs card" style="left:96px;top:1215px;width:356px;height:475px"><img class="cover" src="{G['k2']}" style="object-position:50% 62%" alt=""></div>
<div class="abs card" style="left:628px;top:1215px;width:356px;height:475px"><img class="cover" src="{G['k3']}" style="object-position:48% 50%" alt=""></div>
<div class="abs num" style="left:180px;top:1555px;font-size:150px">02</div>
<div class="abs num" style="left:712px;top:1555px;font-size:150px">03</div>
<div class="abs arr" style="left:72px;top:1430px">‹</div><div class="abs arr" style="left:960px;top:1430px">›</div>
<div class="abs bar"></div>
<div class="abs cap sh" style="left:96px;top:1709px">Awan menyala, kayak mungil</div>
<div class="abs cap sh" style="left:628px;top:1709px">Senja dari balik dahan</div>
<div class="abs ft sh"><b>SunaRi Beach Resort Selayar</b><i></i>18.02–18.29 WITA</div>
</div></body></html>'''
(D / "story_kolase_9des.html").write_text(html); print("ok")
