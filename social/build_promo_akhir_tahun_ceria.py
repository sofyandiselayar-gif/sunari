"""Promo Akhir Tahun versi CERIA: diskon 15% semua tipe bungalow. 1 feed (1080x1350) + 1 story (1080x1920).
Palet Sunset Beach (coral, golden, pink, ocean), latar krem terang, konfeti, stiker 15% bulat seperti matahari.
Ketentuan dari pemilik akun: pesan & menginap 1–31 Des 2026, minimal 2 malam. Foto kamar (boleh dipakai ulang).
(Versi elegan gelap: build_promo_akhir_tahun.py.)
Run: python3 social/build_promo_akhir_tahun_ceria.py && node social/render_promo_akhir_tahun_ceria.js -> social/promo-akhir-tahun/UPLOAD/"""
import pathlib, random
H = pathlib.Path(__file__).resolve().parent
PH1 = "../assets/photos/family-superior-bungalow/01-eksterior-taman.jpg"
PH2 = "../assets/photos/vip-standard-bungalow/04-teras-view-laut.jpg"
LOGO = "../assets/logo-sunari-color.png"
WA = "0821-8903-3044"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500;1,700&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}body{background:#bbb;font-family:Montserrat,sans-serif}
.c{position:relative;overflow:hidden;width:1080px;margin:30px auto;color:#5A3E31;
   background:linear-gradient(180deg,#FFF8EF 0%,#FFF1E2 45%,#FFE0CC 78%,#FDD0BC 100%)}
.rays{position:absolute;left:50%;width:1800px;height:1800px;margin-left:-900px;border-radius:50%;
   background:repeating-conic-gradient(from 0deg,rgba(253,177,93,.10) 0deg 6deg,rgba(253,177,93,0) 6deg 15deg)}
.dot{position:absolute;border-radius:50%}
.star{position:absolute;color:#FDB15D;font-size:34px;line-height:1}
.ph{position:absolute;border-radius:36px;overflow:hidden;box-shadow:0 18px 40px rgba(160,80,40,.25);border:8px solid #fff}
.ph img{width:100%;height:100%;object-fit:cover;filter:saturate(1.12) brightness(1.03)}
.ph2{position:absolute;border-radius:50%;overflow:hidden;border:8px solid #fff;box-shadow:0 12px 30px rgba(160,80,40,.28)}
.ph2 img{width:100%;height:100%;object-fit:cover;filter:saturate(1.1)}
.pill{position:absolute;background:#fff;color:#E2643A;font-weight:800;letter-spacing:.22em;text-transform:uppercase;border-radius:999px;box-shadow:0 6px 16px rgba(160,80,40,.2)}
.badge{position:absolute;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFC36E 0%,#FF9A57 55%,#F2703F 100%);
   box-shadow:0 0 0 10px rgba(255,255,255,.9),0 18px 40px rgba(200,80,30,.4);color:#fff;text-align:center;transform:rotate(-9deg);
   display:flex;flex-direction:column;align-items:center;justify-content:center;text-shadow:0 2px 6px rgba(150,50,10,.35)}
.badge .t{font-weight:800;letter-spacing:.24em;text-transform:uppercase}
.badge .n{font-family:'Playfair Display',serif;font-weight:700;line-height:.9}
.ttl{position:absolute;left:0;right:0;text-align:center;font-family:'Playfair Display',serif;font-weight:700;color:#5A3E31;line-height:1.04}
.ttl em{font-style:italic;color:#F2703F}
.sub{position:absolute;left:0;right:0;text-align:center;font-weight:600;color:#7A5039}
.chips{position:absolute;left:60px;right:60px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.chips span{font-weight:700;border-radius:999px;color:#fff}
.cards{position:absolute;left:70px;right:70px;display:flex;gap:22px}
.card{flex:1;background:#fff;border-radius:26px;text-align:center;box-shadow:0 10px 24px rgba(160,80,40,.14)}
.card .k{font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:#7BA7B6}
.card .v{font-family:'Playfair Display',serif;font-weight:700;color:#5A3E31}
.wa{position:absolute;left:70px;right:70px;border-radius:999px;background:linear-gradient(90deg,#FF8A5C,#FDB15D);color:#fff;text-align:center;
   box-shadow:0 12px 26px rgba(220,100,40,.35);text-shadow:0 1px 3px rgba(150,50,10,.3)}
.wa .k{font-weight:800;letter-spacing:.26em;text-transform:uppercase}
.wa .v{font-weight:800;letter-spacing:.04em}
.lg{position:absolute;left:50%;transform:translateX(-50%)}
"""
CHIP_COL = ["#FF8A5C", "#7BA7B6", "#FDB15D", "#F7A7A1", "#A67C64"]
TYPES = ["Standard", "VIP Standard", "Superior", "VIP Superior", "Family Superior"]

def confetti(h, seed, avoid):
    rnd = random.Random(seed); out = []
    cols = ["#FF8A5C", "#FDB15D", "#F7A7A1", "#7BA7B6", "#E6C89B"]
    n = 0
    while n < 34:
        x, y, s = rnd.randint(20, 1040), rnd.randint(20, h - 40), rnd.choice([10, 12, 14, 18, 22])
        if any(a <= y <= b for a, b in avoid): continue
        if rnd.random() < .2: out.append(f'<div class="star" style="left:{x}px;top:{y}px;font-size:{s*2}px">✦</div>')
        else: out.append(f'<div class="dot" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{rnd.choice(cols)};opacity:.85"></div>')
        n += 1
    return "".join(out)

def design(pid, h, L, seed, avoid):
    chips = "".join(f'<span style="background:{c};font-size:{L["chip"]}px;padding:{L["chip_pad"]}">{t}</span>' for t, c in zip(TYPES, CHIP_COL))
    return f'''<div class="c" id="{pid}" style="height:{h}px">
  <div class="rays" style="top:{L["rays"]}px"></div>{confetti(h, seed, avoid)}
  <img class="lg" src="{LOGO}" style="top:{L["logo"]}px;width:{L["logo_w"]}px" alt="">
  <div class="ph" style="left:{L["ph"][0]}px;top:{L["ph"][1]}px;width:{L["ph"][2]}px;height:{L["ph"][3]}px"><img src="{PH1}" style="object-position:40% 55%" alt=""></div>
  <div class="ph2" style="left:{L["ph2"][0]}px;top:{L["ph2"][1]}px;width:{L["ph2"][2]}px;height:{L["ph2"][2]}px"><img src="{PH2}" style="object-position:70% 50%" alt=""></div>
  <div class="pill" style="left:{L["pill"][0]}px;top:{L["pill"][1]}px;font-size:{L["pill"][2]}px;padding:14px 26px">🎉 Promo akhir tahun</div>
  <div class="badge" style="left:{L["badge"][0]}px;top:{L["badge"][1]}px;width:{L["badge"][2]}px;height:{L["badge"][2]}px">
    <div class="t" style="font-size:{L["badge"][3]}px">Diskon</div><div class="n" style="font-size:{L["badge"][4]}px">15%</div></div>
  <div class="ttl" style="top:{L["ttl"][0]}px;font-size:{L["ttl"][1]}px">Liburan akhir tahun<br><em>lebih hemat!</em></div>
  <div class="sub" style="top:{L["sub"][0]}px;font-size:{L["sub"][1]}px">Diskon 15% untuk <b style="color:#F2703F">semua tipe bungalow</b></div>
  <div class="chips" style="top:{L["chips"]}px">{chips}</div>
  <div class="cards" style="top:{L["cards"][0]}px">
    <div class="card" style="padding:{L["cards"][1]}"><div class="k" style="font-size:{L["cards"][2]}px">🗓️ Pesan &amp; menginap</div><div class="v" style="font-size:{L["cards"][3]}px;margin-top:6px">1–31 Des 2026</div></div>
    <div class="card" style="padding:{L["cards"][1]};flex:.72"><div class="k" style="font-size:{L["cards"][2]}px">🌙 Minimal</div><div class="v" style="font-size:{L["cards"][3]}px;margin-top:6px">2 malam</div></div></div>
  <div class="wa" style="top:{L["wa"][0]}px;padding:{L["wa"][1]}"><div class="k" style="font-size:{L["wa"][2]}px">Reservasi via WhatsApp</div><div class="v" style="font-size:{L["wa"][3]}px;margin-top:4px">{WA}</div></div>
</div>'''

FEED = dict(rays=-700, logo=34, logo_w=210, ph=(60, 150, 960, 520), ph2=(770, 520, 220), pill=(92, 186, 20), badge=(70, 540, 230, 22, 86),
            ttl=(722, 66), sub=(872, 28), chips=926, chip=21, chip_pad="9px 20px", cards=(1000, "18px 10px", 17, 40), wa=(1150, "16px 0", 17, 44))
STORY = dict(rays=-560, logo=250, logo_w=230, ph=(60, 395, 960, 540), ph2=(770, 795, 220), pill=(92, 431, 22), badge=(64, 770, 250, 24, 96),
             ttl=(985, 78), sub=(1165, 31), chips=1222, chip=22, chip_pad="10px 22px", cards=(1350, "18px 10px", 18, 42), wa=(1505, "14px 0", 17, 42))
feed = design("promo-ceria-feed", 1350, FEED, 7, [(150, 680), (700, 1310)])
story = design("promo-ceria-story", 1920, STORY, 11, [(240, 380), (395, 960), (980, 1640)])
for name, html in [("promo_akhir_tahun_ceria_feed.html", feed), ("promo_akhir_tahun_ceria_story.html", story)]:
    (H / name).write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
print("ok")
