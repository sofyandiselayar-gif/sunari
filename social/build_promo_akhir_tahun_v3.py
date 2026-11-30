"""Promo Akhir Tahun v3: CERIA namun tetap ELEGAN. Diskon 15% semua tipe bungalow. Feed 1080x1350 + story 1080x1920.
Latar krem terang dengan cahaya senja lembut, foto lengkung (arch, motif brand) bergaris emas, stiker 15% bulat coral-emas,
tipografi serif (Cormorant Garamond + Playfair Display), garis tipis, sedikit kilau emas.
Ketentuan dari pemilik akun: pesan & menginap 1–31 Des 2026, minimal 2 malam. Foto kamar (boleh dipakai ulang).
Run: python3 social/build_promo_akhir_tahun_v3.py && node social/render_promo_akhir_tahun_v3.js -> social/promo-akhir-tahun/UPLOAD/"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
PH = "../assets/photos/family-superior-bungalow/01-eksterior-taman.jpg"
LOGO = "../assets/logo-sunari-color.png"
WA = "0821-8903-3044"
GOLD = "#C99A5B"; CORAL = "#E9774A"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Playfair+Display:ital,wght@0,500;1,500&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#bbb;font-family:Montserrat,sans-serif}}
.c{{position:relative;overflow:hidden;width:1080px;margin:30px auto;color:#5A3E31;text-align:center;
   background:radial-gradient(60% 40% at 88% 8%,rgba(253,177,93,.30),rgba(253,177,93,0) 70%),
              radial-gradient(55% 35% at 8% 96%,rgba(247,167,161,.38),rgba(247,167,161,0) 70%),
              linear-gradient(180deg,#FFFBF5 0%,#FBF4EC 55%,#F9E9DC 100%)}}
.fr{{position:absolute;inset:30px;border:1px solid rgba(201,154,91,.6)}}
.fr2{{position:absolute;inset:40px;border:1px solid rgba(201,154,91,.25)}}
.sp{{position:absolute;color:{GOLD};line-height:1}}
.cap{{font-weight:600;text-transform:uppercase;letter-spacing:.42em}}
.orn{{display:flex;align-items:center;justify-content:center;gap:18px;color:{CORAL}}}
.orn i{{display:block;width:90px;height:1px;background:linear-gradient(90deg,rgba(233,119,74,0),{CORAL})}}
.orn i:last-child{{transform:scaleX(-1)}}
.arch-o{{position:absolute;border:1.5px solid {GOLD};border-bottom:none}}
.arch{{position:absolute;overflow:hidden;box-shadow:0 16px 36px rgba(140,80,40,.18)}}
.arch img{{width:100%;height:100%;object-fit:cover;filter:saturate(1.1) brightness(1.03)}}
.badge{{position:absolute;border-radius:50%;background:radial-gradient(circle at 32% 28%,#FFC982 0%,#FF9F64 52%,#E9774A 100%);
   color:#fff;box-shadow:0 14px 30px rgba(200,90,40,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-8deg)}}
.badge:before{{content:"";position:absolute;inset:9px;border-radius:50%;border:1.5px solid rgba(255,255,255,.75)}}
.badge .t{{font-weight:600;letter-spacing:.34em;text-transform:uppercase;text-shadow:0 1px 4px rgba(150,50,10,.3)}}
.badge .n{{font-family:'Cormorant Garamond',serif;font-weight:600;line-height:.85;text-shadow:0 2px 6px rgba(150,50,10,.3)}}
.ttl{{position:absolute;left:0;right:0;font-family:'Playfair Display',serif;font-weight:500;color:#4A3426;line-height:1.08}}
.ttl em{{font-style:italic;color:{CORAL}}}
.types{{position:absolute;left:60px;right:60px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#8A6A55}}
.types b{{color:{GOLD};font-weight:600;margin:0 .35em}}
.info{{position:absolute;left:110px;right:110px;display:flex;border-top:1px solid rgba(201,154,91,.6);border-bottom:1px solid rgba(201,154,91,.6)}}
.info>div{{flex:1}}.info .sep{{flex:none;width:1px;background:rgba(201,154,91,.6)}}
.info .k{{font-weight:600;letter-spacing:.32em;text-transform:uppercase;color:{CORAL}}}
.info .v{{font-family:'Cormorant Garamond',serif;font-weight:600;color:#4A3426}}
.wa{{position:absolute;left:50%;transform:translateX(-50%);border-radius:999px;color:#fff;white-space:nowrap;
   background:linear-gradient(90deg,#E9774A,#F4A45E);box-shadow:0 10px 22px rgba(220,110,50,.28)}}
.wa .k{{font-weight:600;letter-spacing:.32em;text-transform:uppercase;opacity:.95}}
.wa .v{{font-family:'Cormorant Garamond',serif;font-weight:600;letter-spacing:.03em}}
.lg{{position:absolute;left:50%;transform:translateX(-50%)}}
"""
def sparkles(spots):
    return "".join(f'<div class="sp" style="left:{x}px;top:{y}px;font-size:{s}px;opacity:{o}">✦</div>' for x, y, s, o in spots)

def design(pid, h, L):
    ax, ay, aw, ah = L["arch"]; r = aw // 2
    return f'''<div class="c" id="{pid}" style="height:{h}px"><div class="fr"></div><div class="fr2"></div>{sparkles(L["sp"])}
  <img class="lg" src="{LOGO}" style="top:{L["logo"][0]}px;width:{L["logo"][1]}px" alt="">
  <div style="position:absolute;left:0;right:0;top:{L["kick"][0]}px"><div class="orn"><i></i><span class="cap" style="font-size:{L["kick"][1]}px;color:{CORAL}">Promo akhir tahun</span><i></i></div></div>
  <div class="arch-o" style="left:{ax-14}px;top:{ay-14}px;width:{aw+28}px;height:{ah+14}px;border-radius:{r+14}px {r+14}px 0 0"></div>
  <div class="arch" style="left:{ax}px;top:{ay}px;width:{aw}px;height:{ah}px;border-radius:{r}px {r}px 0 0"><img src="{PH}" style="object-position:{L["pos"]}" alt=""></div>
  <div class="badge" style="left:{L["badge"][0]}px;top:{L["badge"][1]}px;width:{L["badge"][2]}px;height:{L["badge"][2]}px">
    <div class="t" style="font-size:{L["badge"][3]}px">Diskon</div><div class="n" style="font-size:{L["badge"][4]}px">15%</div></div>
  <div class="ttl" style="top:{L["ttl"][0]}px;font-size:{L["ttl"][1]}px">Liburan akhir tahun,<br><em>lebih hemat &amp; hangat.</em></div>
  <div class="types" style="top:{L["types"][0]}px;font-size:{L["types"][1]}px;line-height:1.7">Diskon 15% untuk semua tipe bungalow<br>
    Standard<b>·</b>VIP Standard<b>·</b>Superior<b>·</b>VIP Superior<b>·</b>Family Superior</div>
  <div class="info" style="top:{L["info"][0]}px">
    <div style="padding:{L["info"][1]}"><div class="k" style="font-size:{L["info"][2]}px">Pesan &amp; menginap</div><div class="v" style="font-size:{L["info"][3]}px;margin-top:4px">1 – 31 Des 2026</div></div>
    <div class="sep"></div>
    <div style="padding:{L["info"][1]};flex:.7"><div class="k" style="font-size:{L["info"][2]}px">Minimal</div><div class="v" style="font-size:{L["info"][3]}px;margin-top:4px">2 malam</div></div></div>
  <div class="wa" style="top:{L["wa"][0]}px;padding:{L["wa"][1]}"><div class="k" style="font-size:{L["wa"][2]}px">Reservasi via WhatsApp</div><div class="v" style="font-size:{L["wa"][3]}px;margin-top:2px">{WA}</div></div>
</div>'''

FEED = dict(logo=(62, 180), kick=(162, 17), arch=(250, 214, 580, 560), pos="42% 50%", badge=(700, 600, 200, 17, 92),
            ttl=(800, 54), types=(940, 15), info=(1030, "12px 0", 15, 38), wa=(1150, "12px 64px", 14, 40),
            sp=[(120, 300, 26, .8), (930, 260, 18, .7), (170, 690, 16, .6), (900, 820, 22, .7), (110, 1040, 14, .5), (960, 1020, 18, .6)])
STORY = dict(logo=(255, 210), kick=(390, 19), arch=(200, 470, 680, 640), pos="42% 50%", badge=(700, 950, 230, 19, 106),
             ttl=(1160, 64), types=(1325, 17), info=(1425, "14px 0", 16, 42), wa=(1555, "12px 70px", 14, 42),
             sp=[(110, 560, 30, .8), (950, 520, 20, .7), (150, 1000, 18, .6), (940, 1180, 24, .7), (100, 1450, 16, .5), (980, 1440, 18, .6)])
for name, html in [("promo_akhir_tahun_v3_feed.html", design("promo-v3-feed", 1350, FEED)),
                   ("promo_akhir_tahun_v3_story.html", design("promo-v3-story", 1920, STORY))]:
    (H / name).write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{html}</body></html>')
print("ok")
