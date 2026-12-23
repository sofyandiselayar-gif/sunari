"""Story terima kasih versi "menarik": foto senja penuh, tiket miring, stiker peserta, hitung mundur.
Run: python3 social/build_terimakasih_fancy.py && node social/render_terimakasih_fancy.js"""
import pathlib, datetime
H = pathlib.Path(__file__).parent
BG = "../assets/photos/senja/74-matahari-menyentuh-laut-kapal.jpg"
EVENT = datetime.date(2026, 12, 31)
def spark(x, y, s, rot=0, op=1):
    rays = "".join(f'<line x1="0" y1="{-s*.25:.0f}" x2="0" y2="{-s}" transform="rotate({a})"/>' for a in range(0, 360, 30))
    dots = "".join(f'<circle cx="0" cy="{-s*1.12:.0f}" r="{s*.035:.1f}" transform="rotate({a+15})"/>' for a in range(0, 360, 30))
    return f'<svg class="sp" style="left:{x}px;top:{y}px;opacity:{op}" width="{s*2.4:.0f}" height="{s*2.4:.0f}" viewBox="{-s*1.2} {-s*1.2} {s*2.4} {s*2.4}"><g transform="rotate({rot})" stroke="#FDC27A" stroke-width="{s*.03:.1f}" stroke-linecap="round" fill="#FDD08A">{rays}{dots}</g></svg>'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
#s{width:1080px;height:1920px;position:relative;overflow:hidden;color:#FBF4EC;font-family:Montserrat,sans-serif;background:#120C08}
.bg{position:absolute;inset:-40px;background:url(BGURL) center 42%/cover;filter:blur(6px) saturate(1.15);transform:scale(1.04)}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,10,6,.82) 0%,rgba(18,10,6,.35) 26%,rgba(18,10,6,.15) 45%,rgba(18,10,6,.55) 75%,rgba(12,8,5,.92) 100%)}
.sp{position:absolute}
.hd{position:absolute;left:0;right:0;top:120px;text-align:center}
.hd img{width:200px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.4))}
.eye{display:inline-block;margin-top:24px;padding:12px 30px;border:1.5px solid rgba(253,177,93,.8);border-radius:40px;font-weight:600;font-size:21px;letter-spacing:.36em;color:#FDD08A;text-transform:uppercase;background:rgba(20,12,6,.35);backdrop-filter:blur(4px)}
.th{font-family:'Josefin Sans',sans-serif;font-weight:200;font-size:124px;line-height:1;letter-spacing:.05em;text-transform:uppercase;margin-top:26px;text-shadow:0 4px 30px rgba(0,0,0,.45)}
.sub{font-family:'Playfair Display',serif;font-style:italic;font-size:60px;margin-top:6px;background:linear-gradient(90deg,#FFD38A,#FF9E6B 60%,#F7A7A1);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 2px 10px rgba(0,0,0,.35))}
.tkw{position:absolute;left:50%;top:585px;width:370px;margin-left:-165px;transform:rotate(4deg)}
.tkw:before{content:"";position:absolute;inset:-40px;border-radius:80px;background:radial-gradient(closest-side,rgba(253,177,93,.45),transparent);filter:blur(30px);z-index:-1}
.tkw img{width:100%;display:block;border-radius:24px 24px 0 0;box-shadow:0 40px 70px rgba(0,0,0,.65),0 0 0 1px rgba(255,255,255,.06)}
.st{position:absolute;left:110px;top:980px;width:250px;height:250px;border-radius:50%;transform:rotate(-10deg);
 background:radial-gradient(circle at 35% 30%,#FFE0A8,#FDB15D 45%,#E8834A);color:#2A1508;display:flex;flex-direction:column;align-items:center;justify-content:center;
 box-shadow:0 18px 40px rgba(0,0,0,.5),inset 0 0 0 8px rgba(255,255,255,.25)}
.st:after{content:"";position:absolute;inset:14px;border-radius:50%;border:2px dashed rgba(42,21,8,.45)}
.st b{font-family:'Josefin Sans',sans-serif;font-weight:300;font-size:108px;line-height:.9}
.st span{font-weight:700;font-size:21px;letter-spacing:.22em;margin-top:6px}
.cd{position:absolute;left:0;right:0;top:1760px;display:flex;justify-content:center;align-items:center;gap:22px}
.pill{display:flex;align-items:baseline;gap:14px;padding:14px 34px;border-radius:50px;background:linear-gradient(90deg,#FDB15D,#FF8A5C);color:#2A1508;box-shadow:0 10px 30px rgba(255,138,92,.4)}
.pill b{font-family:'Josefin Sans',sans-serif;font-weight:400;font-size:52px;line-height:1}
.pill span{font-weight:700;font-size:22px;letter-spacing:.2em}
.dt{font-weight:600;font-size:21px;letter-spacing:.16em;text-transform:uppercase;color:rgba(251,244,236,.92)}
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@200;300;400&family=Playfair+Display:ital@1&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">'
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()  # WITA
def page(ticket, n, t, bg=BG, today=TODAY):
    days = (EVENT - today).days
    sparks = spark(10, 20, 95, 0, .85) + spark(880, 60, 70, 15, .75) + spark(830, 700, 95, 8, .8) + spark(40, 640, 60, 20, .6) + spark(860, 1300, 50, 0, .55)
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS.replace("BGURL", bg)}</style></head><body><div id="s">
<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE3A8"/><stop offset="1" stop-color="#FF8A5C"/></linearGradient></defs></svg>
<div class="bg"></div><div class="ov"></div>{sparks}
<div class="hd"><img src="../assets/logo-sunari-color-dark.png" alt=""><br><div class="eye">{t["eye"]}</div>
 <div class="th">{t["th"]}</div><div class="sub">{t["sub"]}</div></div>
<div class="tkw"><img src="story-terima-kasih/src/{ticket}" alt=""></div>
<div class="st"><b>{n}</b><span>{t["guests"]}</span></div>
<div class="cd"><div class="pill"><b>{days}</b><span>{t["days"]}</span></div><div class="dt">{t["date"]}</div></div>
</div></body></html>'''
ID = dict(eye="Reservasi diterima", th="Terima kasih", sub="&amp; Selamat Tahun Baru 2027", guests="PESERTA", days="HARI LAGI", date="Sampai jumpa 31.12 · Pantai Sunari")
EN = dict(eye="Reservation confirmed", th="Thank you", sub="&amp; Happy New Year 2027", guests="GUESTS", days="DAYS TO GO", date="See you 31.12 · Sunari Beach")
(H / "terimakasih_sda_fancy.html").write_text(page("tiket-sda-blur.png", 15, ID))
(H / "terimakasih_sda_fancy_en.html").write_text(page("tiket-sda-blur.png", 15, EN))
BG_D = "../assets/photos/senja/47-payung-di-antara-kelapa-1755.jpg"
(H / "terimakasih_diah_fancy.html").write_text(page("tiket-diah-blur.jpg", 3, ID, BG_D))
(H / "terimakasih_diah_fancy_en.html").write_text(page("tiket-diah-blur.jpg", 3, EN, BG_D))
print("ok")
