"""Story "Cuaca Hari Ini" Pantai Sunari (3 frame, 1080x1920).
Sumber data: BMKG prakiraan cuaca Desa Patikarya (kode 73.01.05.2002), pemutakhiran 20 Des 2026 08.00 WITA.
Edit blok DATA lalu jalankan: python3 social/build_cuaca_hari.py && node social/render_cuaca_hari.js -> social/cuaca-hari/"""
import pathlib, math, datetime as dt
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"
TAG = "#sunarisunsetmoment"; WA = "0821-8903-3044"
# ---------- DATA BMKG ----------
TGL = dt.date(2026, 12, 20); UPDATE = "20 Des 2026 · 08.00 WITA"
NOW = dict(t=29, desc="Berawan", rh=77, wind=20.5, dir="Barat", at="09.10")
HOURS = list(range(10, 24))
COND = ["Berawan"]*4 + ["Hujan Ringan"]*3 + ["Berawan"]*6 + ["Hujan Ringan"]
TEMP = [29,31,32,34,32,30,28,28,28,28,28,28,27,26]
RH   = [76,75,75,77,76,77,81,81,82,77,79,80,84,90]
WIND = [20.5,20.5,22.9,22.9,22.9,20.2,20.2,20.2,18.8,18.8,18.8,18,18,18]
# ---------- hitung ----------
LAT, LON = -6.13, 120.47
def sunset_min(d):
    g = 2*math.pi/365*(d.timetuple().tm_yday-1)
    eot = 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    dec = 0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(math.radians(LAT))*math.cos(dec))-math.tan(math.radians(LAT))*math.tan(dec)))
    return round(720-4*(LON-ha)-eot+480)
SS = sunset_min(TGL); SSH = f"{SS//60:02d}.{SS%60:02d}"
HARI = ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
BULAN = ["","Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
tmax, tmin = max(TEMP), min(TEMP); hmax = HOURS[TEMP.index(tmax)]
rain = [h for h, c in zip(HOURS, COND) if "Hujan" in c]
# ---------- ikon SVG ----------
def ic(kind, s=120, c="#FBF4EC"):
    cloud = f'<path d="M30 78a18 18 0 0 1 4-35 26 26 0 0 1 50-4 20 20 0 0 1 2 39z" fill="{c}"/>'
    if kind == "cloud": body = cloud
    elif kind == "rain": body = f'<g transform="translate(0,-8)">{cloud}</g>' + "".join(f'<path d="M{x} 78l-7 18" stroke="#7BA7B6" stroke-width="7" stroke-linecap="round"/>' for x in (38,56,74))
    elif kind == "sun": body = f'<circle cx="60" cy="60" r="22" fill="#FDB15D"/>' + "".join(f'<path d="M60 18v12" stroke="#FDB15D" stroke-width="7" stroke-linecap="round" transform="rotate({a} 60 60)"/>' for a in range(0,360,45))
    elif kind == "sunset": body = f'<path d="M20 78h80" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M34 78a26 26 0 0 1 52 0z" fill="#FF8A5C"/>' + "".join(f'<path d="M60 20v12" stroke="#FDB15D" stroke-width="6" stroke-linecap="round" transform="rotate({a} 60 78)"/>' for a in (-60,-30,0,30,60)) + f'<path d="M34 94h52M44 106h32" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    elif kind == "wind": body = f'<path d="M14 48h58a12 12 0 1 0-12-12M14 70h76a12 12 0 1 1-12 12M14 92h40" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    elif kind == "drop": body = f'<path d="M60 18C60 18 34 52 34 72a26 26 0 0 0 52 0C86 52 60 18 60 18z" fill="#7BA7B6"/>'
    elif kind == "umb": body = f'<path d="M14 62a46 46 0 0 1 92 0z" fill="#FF8A5C"/><path d="M60 62v32a8 8 0 0 1-16 0" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return f'<svg width="{s}" height="{s}" viewBox="0 0 120 120">{body}</svg>'
KIND = {"Berawan": "cloud", "Hujan Ringan": "rain"}
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#1d140e}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,8,4,.6) 0%,rgba(15,8,4,.2) 30%,rgba(15,8,4,.25) 55%,rgba(15,8,4,.7) 100%)}
.sh{color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.55)}
.top{position:absolute;left:64px;right:64px;top:150px;display:flex;align-items:center;justify-content:space-between}
.pill{font-weight:800;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#FBF4EC;background:rgba(15,8,4,.45);border:1px solid rgba(251,244,236,.35);padding:12px 20px;border-radius:999px}
.ttl{font-family:'Playfair Display',serif;font-weight:600;font-size:112px;line-height:1}
.ttl i{font-style:italic;font-weight:500;color:#FDB15D}
.date{font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:#FDB15D}
.big{font-family:'Playfair Display',serif;font-weight:600;font-size:300px;line-height:.9}
.big sup{font-size:120px;vertical-align:top;position:relative;top:30px}
.desc{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:84px}
.unit{font-weight:700;font-size:26px;letter-spacing:.2em;text-transform:uppercase}
.card{position:absolute;left:48px;right:48px;bottom:250px;background:rgba(251,244,236,.95);border-radius:36px;padding:28px 40px 22px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.row{display:flex;align-items:center;gap:26px;padding:14px 0;border-bottom:1.5px solid rgba(138,95,72,.2)}
.row:last-of-type{border-bottom:none}
.row .t{font-family:'Playfair Display',serif;font-weight:600;font-size:46px;color:#C0592C;width:270px;flex:none;line-height:1.05}
.row .t small{display:block;font-family:Montserrat;font-weight:700;font-size:18px;letter-spacing:.14em;color:#7A5039;margin-top:4px}
.row .l b{display:block;font-weight:800;font-size:30px;color:#3B2819}
.row .l span{font-size:23px;color:#6B4C3B}
.row .ico{flex:none;width:92px;height:92px;border-radius:24px;background:#5A3E31;display:flex;align-items:center;justify-content:center}
.ft{display:flex;justify-content:space-between;margin-top:14px;padding-top:14px;border-top:1.5px solid rgba(138,95,72,.3);font-weight:800;font-size:17px;letter-spacing:.2em;text-transform:uppercase;color:#7A5039}
.chips{display:flex;gap:16px;margin-top:40px}
.chip{display:flex;align-items:center;gap:14px;background:rgba(15,8,4,.5);border:1px solid rgba(251,244,236,.35);border-radius:28px;padding:16px 26px 16px 18px;font-weight:700;font-size:26px}
.chip small{display:block;font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#FDB15D;font-weight:800}
.note{font-size:20px;font-weight:600;color:#6B4C3B;margin-top:12px}
"""
def top(): return f'<div class="top"><img src="{LOGO}" style="width:250px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt=""><span class="pill">Pantai Sunari</span></div>'
dtxt = f"{HARI[TGL.weekday()]} · {TGL.day} {BULAN[TGL.month]} {TGL.year}"
# --- frame 1: ringkasan ---
f1 = f'''<div class="s" id="cuaca-1"><img class="bg" src="{P}pantai/{{PF1}}" style="object-position:50% 50%" alt=""><div class="veil"></div>{top()}
 <div class="sh" style="position:absolute;left:64px;right:64px;top:300px"><div class="ttl">Cuaca <i>Hari Ini</i></div><div class="date" style="margin-top:14px">{dtxt}</div>
  <div style="display:flex;align-items:center;gap:30px;margin-top:70px">{ic("cloud",220)}<div><div class="big">{NOW["t"]}<sup>°C</sup></div></div></div>
  <div class="desc" style="margin-top:10px">{NOW["desc"]} di Patikarya</div>
  <div class="unit" style="margin-top:16px">Kondisi pukul {NOW["at"]} WITA</div>
  <div class="chips"><div class="chip">{ic("drop",52)}<div><small>Lembap</small>{NOW["rh"]}%</div></div><div class="chip">{ic("wind",52)}<div><small>Angin</small>{str(NOW["wind"]).replace(".",",")} km/jam</div></div></div></div>
 <div class="card" style="bottom:300px"><div class="row" style="padding-top:0"><div class="ico">{ic("umb",64)}</div><div class="l"><b>Siang ini panas, sore bisa hujan ringan</b><span>Bawa payung tipis kalau mau jalan sore</span></div></div><div class="ft"><span>Sumber: BMKG</span><span>Geser →</span></div></div></div>'''
# --- frame 2: per waktu ---
def blk(label, rng, title, sub, kind):
    return f'<div class="row"><div class="t">{label}<small>{rng}</small></div><div class="ico">{ic(kind,64)}</div><div class="l"><b>{title}</b><span>{sub}</span></div></div>'
s_i = lambda a, b: [i for i, h in enumerate(HOURS) if a <= h <= b]
rg = lambda a, b: (min(TEMP[i] for i in s_i(a, b)), max(TEMP[i] for i in s_i(a, b)))
r1 = rg(10, 13); r2 = rg(14, 16); r3 = rg(17, 19); r4 = rg(20, 23)
f2 = f'''<div class="s" id="cuaca-2"><img class="bg" src="{P}senja/07-payung-kursi-pantai.jpg" style="object-position:50% 50%" alt=""><div class="veil"></div>{top()}
 <div class="sh" style="position:absolute;left:64px;right:64px;top:300px"><div class="ttl">Jam <i>Berapa?</i></div><div class="date" style="margin-top:14px">Prakiraan hari ini, WITA</div></div>
 <div class="card" style="bottom:250px">
  {blk("10.00–13.59", f"{r1[0]}–{r1[1]}°C", "Berawan & terik", f"Paling panas, bisa sampai {tmax}°C jam {hmax}.00", "cloud")}
  {blk("14.00–16.59", f"{r2[0]}–{r2[1]}°C", "Hujan ringan", "Tunda main di pantai, ngopi dulu di resto", "rain")}
  {blk("17.00–19.59", (f"{r3[0]}°C" if r3[0]==r3[1] else f"{r3[0]}–{r3[1]}°C"), "Berawan, tidak hujan", f"Matahari terbenam {SSH}, siap ke pantai!", "sunset")}
  {blk("20.00–22.59", f"{r4[0]}–{r4[1]}°C", "Berawan, nyaman", "Enak untuk makan malam & santai", "cloud")}
  {blk("23.00", f"{TEMP[-1]}°C", "Hujan ringan mulai", "Waktunya istirahat di kamar", "rain")}
  <div class="note">Data per jam BMKG. Kondisi bisa berubah sewaktu-waktu.</div></div></div>'''
# --- frame 3: tips & CTA ---
f3 = f'''<div class="s" id="cuaca-3"><img class="bg" src="{P}senja/35-matahari-cakrawala-1751.jpg" style="object-position:50% 45%" alt=""><div class="veil"></div>{top()}
 <div class="sh" style="position:absolute;left:64px;right:64px;top:300px"><div class="ttl">Tips <i>Hari Ini</i></div><div class="date" style="margin-top:14px">{dtxt}</div>
  <div class="unit" style="margin-top:60px;font-size:30px">Matahari terbenam</div><div class="big" style="font-size:240px">{SSH}</div><div class="unit" style="margin-top:14px">WITA · Pantai Sunari</div></div>
 <div class="card" style="bottom:250px">
  <div class="row" style="padding-top:0"><div class="ico">{ic("umb",64)}</div><div class="l"><b>Bawa payung atau jas hujan</b><span>Hujan ringan sekitar jam 14.00–17.00</span></div></div>
  <div class="row"><div class="ico">{ic("sun",64)}</div><div class="l"><b>Pakai tabir surya siang hari</b><span>Cuaca berawan tapi tetap terik, hingga {tmax}°C</span></div></div>
  <div class="row"><div class="ico">{ic("wind",64)}</div><div class="l"><b>Angin cukup kencang dari Barat</b><span>18–23 km/jam, hati-hati naik kayak</span></div></div>
  <div class="row"><div class="ico">{ic("sunset",64)}</div><div class="l"><b>Datang jam {(SS-40)//60:02d}.{(SS-40)%60:02d} untuk senja terbaik</b><span>Pesan lewat WhatsApp {WA}</span></div></div>
  <div class="ft"><span>Pantai Sunari · Selayar</span><span>{TAG}</span></div></div></div>'''
f1 = f1.replace("{PF1}", "../senja/03-kayak-matahari-merah.jpg".split("/")[-1]) if False else f1.replace("pantai/{PF1}", "senja/03-kayak-matahari-merah.jpg")
(H / "cuaca_hari.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{f1}{f2}{f3}</body></html>')
print("OK", SSH, tmax, tmin, rain)
