"""Feed Instagram "Selamat Hari Jadi Kepulauan Selayar ke-421" (1080x1440, 3:4). Gaya sama dengan feed Promo Akhir Bulan, soft selling.
Run: python3 social/build_hari_jadi_selayar.py && node social/render_hari_jadi_selayar.js -> social/hari-jadi-selayar/hari-jadi-feed.png"""
import pathlib
H = pathlib.Path(__file__).parent
LOGO_D = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/senja/35-matahari-cakrawala-1751.jpg"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Playfair+Display:ital,wght@0,400;1,400&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
GOLD = "#E9C48A"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1440px;margin:30px auto;background:#120b06;color:#FBF4EC;text-align:center}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%;filter:saturate(1.05) contrast(1.04)}}
.vt{{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(14,8,4,.7),rgba(14,8,4,.3) 75%,rgba(14,8,4,0))}}
.vb{{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(0deg,rgba(14,8,4,.9),rgba(14,8,4,.72) 62%,rgba(14,8,4,0))}}
.fr{{position:absolute;inset:34px;border:1px solid rgba(233,196,138,.55)}}
.fr2{{position:absolute;inset:46px;border:1px solid rgba(233,196,138,.22)}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);top:88px;width:200px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))}}
.cap{{font-weight:600;font-size:20px;letter-spacing:.5em;text-transform:uppercase;color:{GOLD}}}
.orn{{display:flex;align-items:center;justify-content:center;gap:22px;color:{GOLD}}}
.orn i{{display:block;width:120px;height:1px;background:linear-gradient(90deg,rgba(233,196,138,0),{GOLD})}}
.orn i:last-child{{transform:scaleX(-1)}}
.orn b{{width:9px;height:9px;transform:rotate(45deg);border:1px solid {GOLD}}}
.sh{{text-shadow:0 2px 16px rgba(0,0,0,.55)}}
.cg{{font-family:'Cormorant Garamond',serif}}
"""
html = f'''<div class="s" id="hari-jadi-feed"><img class="bg" src="{P}" alt="">
  <div class="vt"></div><div class="vb"></div><div class="fr"></div><div class="fr2"></div>
  <img class="lg" src="{LOGO_D}" alt="">
  <div class="sh" style="position:absolute;left:90px;right:90px;top:196px">
    <div class="cap" style="font-size:19px;color:#FBF4EC;margin-bottom:18px">Dirgahayu</div>
    <div class="cg" style="font-weight:500;font-size:100px;line-height:.98">Selamat<br><i style="color:{GOLD};font-weight:400">Hari Jadi Selayar</i></div></div>
  <div class="sh" style="position:absolute;left:90px;right:90px;top:752px">
    <div class="orn"><i></i><b></b><i></i></div>
    <div class="cap" style="margin-top:24px;color:#FBF4EC">Hari Jadi ke</div>
    <div class="cg" style="font-weight:500;font-size:150px;line-height:.9;color:{GOLD};margin-top:6px">421</div>
    <div class="cg" style="font-style:italic;font-size:44px;margin-top:6px">Kabupaten Kepulauan Selayar</div>
    <div class="cg" style="font-style:italic;font-size:38px;line-height:1.25;margin:20px 50px 0;color:#F3E3CC">“Dari tepi pantai kami, terima kasih untuk setiap senja yang membuat Selayar terasa seperti rumah.”</div>
    <div style="display:flex;justify-content:center;margin-top:24px;border-top:1px solid rgba(233,196,138,.45);border-bottom:1px solid rgba(233,196,138,.45)">
      <div style="flex:1;padding:12px 0"><div class="cap" style="font-size:17px">Tanggal</div><div class="cg" style="font-size:40px;margin-top:6px">29 November 2026</div></div></div>
    <div class="cap" style="margin-top:22px;font-size:18px;letter-spacing:.4em">SunaRi Beach Resort Selayar</div>
    <div class="cg" style="font-size:46px;margin-top:4px;font-style:italic;color:{GOLD}">#sunarisunsetmoment</div></div></div>'''
(H / "hari_jadi_selayar.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')

# ---- versi story 9:16 (1080x1920)
CSSS = CSS.replace("height:1440px", "height:1920px").replace("object-position:50% 100%", "object-position:50% 100%") \
          .replace("height:520px;background:linear-gradient(180deg", "height:640px;background:linear-gradient(180deg") \
          .replace("height:760px;background:linear-gradient(0deg", "height:900px;background:linear-gradient(0deg") \
          .replace("inset:34px", "inset:46px").replace("inset:46px;border:1px solid rgba(233,196,138,.22)", "inset:58px;border:1px solid rgba(233,196,138,.22)") \
          .replace("top:88px;width:200px;", "top:250px;width:220px;")
story = html.replace('id="hari-jadi-feed"', 'id="hari-jadi-story"').replace('top:196px">', 'top:372px">').replace('top:752px">', 'top:1170px">')
(H / "hari_jadi_selayar_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSSS}</style></head><body>{story}</body></html>')
