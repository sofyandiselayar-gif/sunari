"""Story harian "Selamat Pagi" 4–31 Des 2026 (1 story per hari, 1080x1920, tema pagi).
Jam matahari terbit dihitung astronomis untuk Pantai Sunari (6.13°LS, 120.47°BT, WITA).
Run: python3 social/grade_pagi.py && python3 social/build_pagi_harian.py && node social/render_pagi_harian.js
-> social/pagi-harian/pagi-YYYY-MM-DD.jpg (1080x1920, HD)"""
import pathlib, math, datetime as dt
from grade_pagi import JOBS
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color-dark.png"; G = "../assets/photos/graded/pagi__"
LAT, LON = -6.13, 120.47
def sunrise_min(d):
    g = 2 * math.pi / 365 * (d.timetuple().tm_yday - 1)
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = 0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(LAT)) * math.cos(dec)) - math.tan(math.radians(LAT)) * math.tan(dec)))
    return round(720 - 4 * (LON + ha) - eot + 480)
hm = lambda m: f"{m // 60:02d}.{m % 60:02d}"
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
LINES = [("Laut masih tenang,", "pagi baru saja dimulai."),
         ("Kopi pertama,", "di meja yang menghadap laut."),
         ("Bangun tanpa alarm,", "birunya laut sudah menunggu."),
         ("Jalan pelan di bawah kamboja,", "tak ada yang terburu-buru."),
         ("Cahaya pagi singgah di teras,", "hangatnya datang pelan-pelan."),
         ("Dua kursi, satu pohon,", "dan pagi yang panjang."),
         ("Atap A-frame, langit biru,", "pagi khas SunaRi."),
         ("Duduk sebentar di taman,", "biarkan pagi yang bicara."),
         ("Teras kayu, angin laut,", "pagi yang enggan selesai."),
         ("Pulau Gusung di seberang,", "jelas terlihat pagi ini."),
         ("Dari tangga teras,", "taman menyapa lebih dulu."),
         ("Selamat pagi dari Selayar,", "semoga harimu setenang laut."),
         ("Jalan kecil menuju bungalow,", "pagi menyambut di ujungnya."),
         ("Selimut masih hangat,", "matahari sudah mengetuk."),
         ("Jendela terbuka ke laut,", "pagi masuk tanpa permisi."),
         ("Bougenvil mekar di taman,", "akhir pekan dimulai pelan."),
         ("Satu kamar, banyak cerita,", "pagi bersama keluarga."),
         ("Jembatan kecil di taman,", "menyeberang ke hari yang baru."),
         ("Berendam di bawah langit,", "pagi tak perlu terburu-buru."),
         ("Teras menghadap laut,", "tempat terbaik menyapa pagi."),
         ("Tidur di bawah atap A-frame,", "bangun dengan hati ringan."),
         ("Damai di pagi Natal,", "hangat dari Selayar."),
         ("Pintu kaca terbuka,", "angin pagi ikut masuk."),
         ("Di antara palem dan kamboja,", "pagi terasa lebih hijau."),
         ("Seprai rapi, kayu hangat,", "pagi yang sederhana."),
         ("Kursi di teras samping,", "menunggu secangkir teh pagi."),
         ("Rumah panggung di tepi pantai,", "pagi menyapa dari ketinggian."),
         ("Pagi terakhir di 2026,", "terima kasih sudah singgah.")]
assert len(LINES) == len(JOBS)
SPECIAL = {dt.date(2026, 12, 25): "Selamat Hari Natal", dt.date(2026, 12, 31): "Pagi terakhir 2026"}
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#e9dccb}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.veil{position:absolute;inset:0;background:radial-gradient(ellipse 620px 260px at 50% 450px,rgba(30,18,10,.42),rgba(30,18,10,0)),radial-gradient(ellipse 640px 300px at 50% 1460px,rgba(30,18,10,.45),rgba(30,18,10,0)),linear-gradient(180deg,rgba(40,24,14,.6) 0%,rgba(40,24,14,.34) 18%,rgba(40,24,14,0) 33%,rgba(40,24,14,0) 58%,rgba(40,24,14,.42) 72%,rgba(40,24,14,.72) 100%)}
.sh{color:#FBF4EC;text-shadow:0 3px 22px rgba(0,0,0,.6),0 2px 4px rgba(0,0,0,.55)}
.top{position:absolute;left:0;right:0;top:170px;text-align:center}
.top img{width:250px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}
.lbl{margin-top:26px;font-weight:700;font-size:22px;letter-spacing:.34em;text-transform:uppercase;color:#FBF4EC}
.hello{margin-top:10px;font-family:'Playfair Display',serif;font-weight:500;font-size:132px;line-height:1.02}
.hello i{font-weight:500;color:#FDB15D}
.date{margin-top:10px;font-weight:800;font-size:25px;letter-spacing:.22em;text-transform:uppercase;color:#FBF4EC}
.bot{position:absolute;left:70px;right:70px;bottom:262px;text-align:center}
.div{display:flex;align-items:center;justify-content:center;gap:16px;margin-bottom:30px}
.div span{width:90px;height:1.5px;background:rgba(253,177,93,.9)}
.div b{width:9px;height:9px;border:1.5px solid #FDB15D;transform:rotate(45deg)}
.q1{font-family:'Playfair Display',serif;font-size:62px;line-height:1.18}
.q2{font-family:'Playfair Display',serif;font-style:italic;font-size:62px;line-height:1.18;color:#FDB15D}
.pill{display:inline-flex;align-items:center;gap:14px;margin-top:40px;padding:14px 28px;border-radius:999px;background:rgba(251,244,236,.94);color:#5A3E31;font-weight:700;font-size:22px;letter-spacing:.16em;text-transform:uppercase;text-shadow:none;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.pill em{font-style:normal;font-family:'Playfair Display',serif;font-weight:600;font-size:34px;letter-spacing:0;color:#C0592C}
.sun{width:30px;height:30px}
.badge{display:inline-block;margin-top:20px;font-weight:800;font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:#fff;background:linear-gradient(90deg,#FDB15D,#FF8A5C);padding:11px 24px;border-radius:999px;text-shadow:0 1px 3px rgba(120,40,10,.45);box-shadow:0 8px 22px rgba(0,0,0,.25)}
.ft{margin-top:26px;font-weight:700;font-size:18px;letter-spacing:.26em;text-transform:uppercase;color:rgba(251,244,236,.92)}
"""
SUN = '<svg class="sun" viewBox="0 0 32 32"><path d="M4 22h24" stroke="#C0592C" stroke-width="2.2" stroke-linecap="round"/><path d="M9 22a7 7 0 0 1 14 0" fill="#FDB15D" stroke="#C0592C" stroke-width="2"/><path d="M16 7v4M6.5 11.5l2.8 2.8M25.5 11.5l-2.8 2.8M3 17h3M26 17h3" stroke="#C0592C" stroke-width="2.2" stroke-linecap="round"/></svg>'
START = dt.date(2026, 12, 4); T = []
for i, ((src, *_), (l1, l2)) in enumerate(zip(JOBS, LINES)):
    d = START + dt.timedelta(i); sr = sunrise_min(d)
    T.append(f'''<div class="s" id="pagi-{d.isoformat()}"><img class="bg" src="{G}{src.replace("/", "__")}" alt=""><div class="veil"></div>
  <div class="top sh"><img src="{LOGO}" alt=""><div class="lbl">Pagi di SunaRi</div>
    <div class="hello">Selamat <i>pagi.</i></div><div class="date">{HARI[d.weekday()]} · {d.day} Desember 2026</div>{f'<div class="badge">{SPECIAL[d]}</div>' if d in SPECIAL else ''}</div>
  <div class="bot sh"><div class="div"><span></span><b></b><span></span></div>
    <div class="q1">{l1}</div><div class="q2">{l2}</div>
    <div class="pill">{SUN}Matahari terbit <em>{hm(sr)}</em> WITA</div>
    <div class="ft">Pantai Sunari · Selayar</div></div></div>''')
(H / "pagi_harian.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "story")
