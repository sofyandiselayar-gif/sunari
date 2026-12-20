"""Story harian "Prediksi Senja" (1080x1920), 1 gambar per hari.
Jam sunset: hitungan astronomis Pantai Sunari. Peluang senja: PERKIRAAN dari kondisi cuaca BMKG jam 17-19 (data/bmkg_patikarya.json).
Perbarui data: ganti data/bmkg_patikarya.json dari halaman BMKG 73.01.05.2002.
Run: python3 social/build_prediksi_senja.py && node social/render_prediksi_senja.js -> social/prediksi-senja/"""
import pathlib, math, json, datetime as dt
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"; TAG = "#sunarisunsetmoment"; WA = "0821-8903-3044"
DATA = json.load(open(H / "data/bmkg_patikarya.json"))
LAT, LON = -6.13, 120.47
def sunset_min(d):
    g = 2*math.pi/365*(d.timetuple().tm_yday-1)
    eot = 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    dec = 0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(math.radians(LAT))*math.cos(dec))-math.tan(math.radians(LAT))*math.tan(dec)))
    return round(720-4*(LON-ha)-eot+480)
hm = lambda m: f"{m//60:02d}.{m%60:02d}"
HARI = ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
BULAN = ["","Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
SCORE = {"Cerah": 5, "Cerah Berawan": 4, "Berawan": 3, "Udara Kabur": 2, "Hujan Ringan": 1, "Hujan Sedang": 1, "Petir": 0, "Hujan Petir": 0}
KIND = {"Cerah": "sun", "Cerah Berawan": "suncloud", "Berawan": "cloud", "Udara Kabur": "haze", "Hujan Ringan": "rain", "Hujan Sedang": "rain", "Petir": "bolt", "Hujan Petir": "bolt"}
def verdict(avg):
    if avg >= 3.5: return 4, "Peluang bagus", "Langit relatif terbuka, matahari dan warna senja kemungkinan terlihat jelas.", "senja/12-kayak-matahari-merah-story.jpg"
    if avg >= 2.5: return 3, "Peluang sedang", "Berawan: matahari bisa terlihat, tapi awan mungkin menutupi sebagian cakrawala.", "senja/35-matahari-cakrawala-1751.jpg"
    if avg >= 1.5: return 2, "Kurang cerah", "Langit cenderung kabur atau hujan ringan, warna senja mungkin pudar.", "senja/38-blue-hour-kayak-1815.jpg"
    return 1, "Kurang pas untuk senja", "BMKG memprakirakan petir sekitar jam senja. Utamakan keselamatan.", "senja/23-pohon-meranggas-senja.jpg"
def ic(kind, s=84):
    cloud = '<path d="M30 78a18 18 0 0 1 4-35 26 26 0 0 1 50-4 20 20 0 0 1 2 39z" fill="#FBF4EC"/>'
    sun = lambda cx,cy,r: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FDB15D"/>'
    rays = "".join(f'<path d="M60 14v12" stroke="#FDB15D" stroke-width="7" stroke-linecap="round" transform="rotate({a} 60 60)"/>' for a in range(0,360,45))
    b = {"cloud": cloud,
         "sun": sun(60,60,22)+rays,
         "suncloud": sun(44,44,18)+'<g transform="translate(14,10) scale(.9)">'+cloud+'</g>',
         "haze": '<path d="M16 44h88M26 62h68M16 80h88M30 98h60" stroke="#E6C89B" stroke-width="8" stroke-linecap="round"/>',
         "rain": f'<g transform="translate(0,-8)">{cloud}</g>'+"".join(f'<path d="M{x} 78l-7 18" stroke="#7BA7B6" stroke-width="7" stroke-linecap="round"/>' for x in (38,56,74)),
         "bolt": f'<g transform="translate(0,-10)">{cloud}</g><path d="M64 66L48 92h14l-6 20 24-30H66l8-16z" fill="#FDB15D"/>'}[kind]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 120 120">{b}</svg>'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#1d140e}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,8,4,.6) 0%,rgba(15,8,4,.15) 30%,rgba(15,8,4,.2) 50%,rgba(15,8,4,.72) 100%)}
.sh{color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.55)}
.top{position:absolute;left:64px;right:64px;top:150px;display:flex;align-items:center;justify-content:space-between}
.pill{font-weight:800;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#FBF4EC;background:rgba(15,8,4,.45);border:1px solid rgba(251,244,236,.35);padding:12px 20px;border-radius:999px}
.ttl{font-family:'Playfair Display',serif;font-weight:600;font-size:104px;line-height:1}
.ttl i{font-style:italic;font-weight:500;color:#FDB15D}
.date{font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:#FDB15D}
.big{font-family:'Playfair Display',serif;font-weight:600;font-size:230px;line-height:.95}
.unit{font-weight:700;font-size:26px;letter-spacing:.2em;text-transform:uppercase}
.card{position:absolute;left:48px;right:48px;bottom:250px;background:rgba(251,244,236,.95);border-radius:36px;padding:30px 40px 22px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.v{display:flex;align-items:center;gap:20px}
.v b{font-family:'Playfair Display',serif;font-weight:600;font-size:56px;color:#A84A24;line-height:1}
.dots{display:flex;gap:10px;margin-left:auto}
.dots i{width:26px;height:26px;border-radius:50%;background:rgba(138,95,72,.25)}
.dots i.on{background:linear-gradient(135deg,#FDB15D,#FF8A5C)}
.why{font-size:25px;line-height:1.35;color:#4B3224;margin-top:12px;font-weight:500}
.hrs{display:flex;gap:12px;margin-top:22px}
.h{flex:1;background:#5A3E31;border-radius:24px;padding:14px 6px 12px;text-align:center;color:#FBF4EC}
.h .j{font-weight:800;font-size:22px;letter-spacing:.08em;color:#FDB15D}
.h .c{font-weight:700;font-size:17px;margin-top:2px;min-height:22px}
.h .t{font-family:'Playfair Display',serif;font-weight:600;font-size:30px}
.h.now{outline:4px solid #FF8A5C}
.tip{margin-top:18px;font-weight:700;font-size:23px;color:#7A5039}
.ft{display:flex;justify-content:space-between;margin-top:14px;padding-top:14px;border-top:1.5px solid rgba(138,95,72,.3);font-weight:800;font-size:16px;letter-spacing:.18em;text-transform:uppercase;color:#7A5039}
.note{font-weight:600;font-size:18px;color:#6B4C3B;margin-top:10px}
"""
T = []
for iso, hrs in DATA["days"].items():
    d = dt.date.fromisoformat(iso); ss = sunset_min(d); sh = ss // 60
    win = [h for h in (sh-1, sh, sh+1) if str(h) in hrs]
    if len(win) < 3: continue
    avg = sum(SCORE[hrs[str(h)]["c"]] for h in win) / len(win)
    dots, label, why, img = verdict(avg)
    strip = "".join(f'<div class="h{" now" if h == sh else ""}"><div class="j">{h:02d}.00</div>{ic(KIND[hrs[str(h)]["c"]])}<div class="c">{hrs[str(h)]["c"]}</div><div class="t">{hrs[str(h)]["t"]}°</div></div>' for h in range(sh-2, sh+2) if str(h) in hrs)
    danger = any("Petir" in hrs[str(h)]["c"] for h in win)
    tip = "Hindari pantai dan kayak saat ada petir." if danger else (f"Datang {hm(ss-40)} untuk golden hour, siapkan payung tipis." if any("Hujan" in hrs[str(h)]["c"] for h in win) else f"Datang {hm(ss-40)} untuk golden hour dan cari spot terbaik.")
    dotsh = "".join(f'<i class="{"on" if k < dots else ""}"></i>' for k in range(4))
    T.append(f'''<div class="s" id="prediksi-{iso}"><img class="bg" src="{P}{img}" style="object-position:50% 45%" alt=""><div class="veil"></div>
  <div class="top"><img src="{LOGO}" style="width:250px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt=""><span class="pill">Pantai Sunari</span></div>
  <div class="sh" style="position:absolute;left:64px;right:64px;top:300px"><div class="ttl">Prediksi <i>Senja</i></div>
   <div class="date" style="margin-top:14px">{HARI[d.weekday()]} · {d.day} {BULAN[d.month]} {d.year}</div>
   <div class="unit" style="margin-top:60px">Matahari terbenam</div><div class="big">{hm(ss)}</div><div class="unit" style="margin-top:14px">WITA · Pantai Sunari</div></div>
  <div class="card"><div class="v"><b>{label}</b><div class="dots">{dotsh}</div></div><div class="why">{why}</div>
   <div class="hrs">{strip}</div><div class="tip">{tip}</div>
   <div class="note">Perkiraan dari prakiraan cuaca BMKG, bukan jaminan. Bisa berubah.</div>
   <div class="ft"><span>Sumber cuaca: BMKG</span><span>{TAG}</span></div></div></div>''')
    print(iso, hm(ss), round(avg, 1), label)
(H / "prediksi_senja.html").write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(T)}</body></html>')
print(len(T), "story")
