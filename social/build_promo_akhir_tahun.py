"""Promo Akhir Tahun: diskon 15% semua tipe bungalow. 1 post feed (1080x1350) + 1 story (1080x1920).
Gaya elegan sama dengan Promo Akhir Bulan (bingkai emas, Cormorant Garamond). Foto kamar (boleh dipakai ulang).
Ketentuan dari pemilik akun: pesan & menginap 1–31 Des 2026, minimal 2 malam.
Run: python3 social/build_promo_akhir_tahun.py && node social/render_promo_akhir_tahun.js -> social/promo-akhir-tahun/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
src = (H / "build_promo_akhir_bulan.py").read_text()
ns = {"__file__": str(H / "build_promo_akhir_bulan.py")}; exec(src[:src.index("html = f'''")], ns)
FONTS, CSS, GOLD, LOGO_D = ns["FONTS"], ns["CSS"], ns["GOLD"], ns["LOGO_D"]

g = (H / "grade_senja_cerita.py").read_text().split("# kekuatan per foto")[0].replace("im.thumbnail((1800, 1800))", "im.thumbnail((2900, 2900))")
gns = {"__file__": str(H / "grade_senja_cerita.py")}; exec(g, gns); gns["grade"]("vip-superior-bungalow/01-eksterior-a-frame.jpg", .45)
P = "../assets/photos/graded/senja__01-eksterior-a-frame.jpg"
WA = "0821-8903-3044"
CSS += """
.s{background:radial-gradient(120% 70% at 50% 40%,#2a1a10 0%,#120b06 70%)}
.pfr{position:absolute;border:1px solid rgba(233,196,138,.7);padding:10px}
.pfr img{display:block;width:100%;height:100%;object-fit:cover}
"""

def body(pid, top_title, top_info, title_size, pct_size, ph):
    x, y, w, h, pos = ph
    return f'''<div class="s" id="{pid}"><div class="fr"></div><div class="fr2"></div>
  <img class="lg" src="{LOGO_D}" alt="">
  <div class="pfr" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{P}" style="object-position:{pos}" alt=""></div>
  <div class="sh" style="position:absolute;left:90px;right:90px;top:{top_title}px">
    <div style="font-family:'Cormorant Garamond',serif;font-weight:500;font-size:{title_size}px;line-height:.98">Promo<br><i style="color:{GOLD};font-weight:400">Akhir Tahun</i></div></div>
  <div class="sh" style="position:absolute;left:90px;right:90px;top:{top_info}px">
    <div class="orn"><i></i><b></b><i></i></div>
    <div class="cap" style="margin-top:22px;color:#FBF4EC">Diskon</div>
    <div style="font-family:'Cormorant Garamond',serif;font-weight:500;font-size:{pct_size}px;line-height:.9;color:{GOLD};margin-top:6px">15%</div>
    <div style="font-family:'Cormorant Garamond',serif;font-style:italic;font-size:44px;margin-top:6px">untuk semua tipe bungalow</div>
    <div style="font-family:Montserrat;font-weight:600;font-size:17px;letter-spacing:.2em;text-transform:uppercase;margin-top:14px;color:#F3E3CC">Standard · VIP Standard · Superior · VIP Superior · Family Superior</div>
    <div style="font-family:'Cormorant Garamond',serif;font-style:italic;font-size:40px;line-height:1.26;margin:20px 30px 0;color:#F3E3CC">“Tutup tahun ini dengan senja yang lebih hangat.”</div>
    <div style="display:flex;justify-content:center;margin-top:24px;border-top:1px solid rgba(233,196,138,.45);border-bottom:1px solid rgba(233,196,138,.45)">
      <div style="flex:1.4;padding:14px 0"><div class="cap" style="font-size:17px">Pesan &amp; menginap</div><div style="font-family:'Cormorant Garamond',serif;font-size:40px;margin-top:6px">1 – 31 Des 2026</div></div>
      <div style="width:1px;background:rgba(233,196,138,.45)"></div>
      <div style="flex:1;padding:14px 0"><div class="cap" style="font-size:17px">Minimal</div><div style="font-family:'Cormorant Garamond',serif;font-size:40px;margin-top:6px">2 malam</div></div></div>
    <div class="cap" style="margin-top:24px;font-size:18px;letter-spacing:.4em">Reservasi via WhatsApp</div>
    <div style="font-family:'Cormorant Garamond',serif;font-size:56px;margin-top:4px">{WA}</div></div></div>'''

story = body("promo-tahun-story", 370, 1085, 96, 136, (140, 600, 800, 450, "50% 35%"))
(H / "promo_akhir_tahun_story.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{story}</body></html>')

# ---- feed 4:5 (1080x1350)
CSSF = CSS.replace("height:1920px", "height:1350px") \
          .replace("height:640px;background:linear-gradient(180deg", "height:470px;background:linear-gradient(180deg") \
          .replace("height:960px;background:linear-gradient(0deg", "height:820px;background:linear-gradient(0deg") \
          .replace("inset:46px", "inset:32px").replace("inset:58px", "inset:44px") \
          .replace("top:250px;width:220px;", "top:76px;width:190px;")
feed = body("promo-tahun-feed", 150, 742, 72, 112, (170, 250, 740, 450, "50% 35%")) \
    .replace("font-size:44px;margin-top:6px\">untuk", "font-size:40px;margin-top:4px\">untuk") \
    .replace("font-size:40px;line-height:1.26;margin:20px 30px 0", "font-size:34px;line-height:1.22;margin:12px 30px 0") \
    .replace("margin-top:24px;border-top", "margin-top:16px;border-top").replace("padding:14px 0", "padding:10px 0") \
    .replace("font-size:40px;margin-top:6px\">1", "font-size:36px;margin-top:4px\">1").replace("font-size:40px;margin-top:6px\">2", "font-size:36px;margin-top:4px\">2") \
    .replace("margin-top:24px;font-size:18px;letter-spacing:.4em", "margin-top:16px;font-size:17px;letter-spacing:.4em") \
    .replace("font-size:56px;margin-top:4px", "font-size:50px;margin-top:2px")
feed = feed.replace("line-height:.98\">Promo<br>", "line-height:.98\">Promo ")
(H / "promo_akhir_tahun_feed.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSSF}</style></head><body>{feed}</body></html>')
print("ok")
