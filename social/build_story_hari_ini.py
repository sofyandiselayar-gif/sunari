"""Story Instagram "Hari Ini di SunaRi" 3 frame (1080x1920): cuaca sekarang + yang perlu diketahui, cuaca per jam, prediksi senja + reservasi.
Data: data/bmkg_patikarya.json (prakiraan per jam BMKG + kondisi 'now'). Jam sunset: hitungan astronomis Pantai Sunari.
Run: python3 social/build_story_hari_ini.py && node social/render_story_hari_ini.js -> social/story-hari-ini/"""
import pathlib, math, json, sys, datetime as dt
BESOK = "besok" in sys.argv  # python3 social/build_story_hari_ini.py besok -> social/story_besok.html
H = pathlib.Path(__file__).parent
LOGO = "../assets/logo-sunari-color-dark.png"; P = "../assets/photos/"; TAG = "#sunarisunsetmoment"
# Foto latar per frame (ganti di sini untuk variasi harian)
FOTO = {1: ("pantai/18-ketapang-kursi-perahu-laut-zoom-9des-1627.jpg", "50% 50%"), 2: ("taman/02-bungalow-bougainvillea.jpg", "50% 50%"), 3: ("senja/11-kayak-dan-pulau.jpg", "50% 45%")}
# foto yang punya cap tanggal di bagian bawah: diperbesar agar cap terpotong
CAP = {"pantai/05-kursi-santai-dan-kayak.jpg": ";transform:scale(1.14);transform-origin:top center",
       "taman/02-bungalow-bougainvillea.jpg": ";transform:scale(1.14);transform-origin:top center"}
if BESOK: FOTO = {1: ("taman/05-meja-taman-view-laut-gazebo.jpg", "50% 50%"), 2: ("taman/10-meja-taman-a-frame-langit.jpg", "50% 50%"), 3: ("aktivitas/08-ayunan-gaun-merah-kelapa.jpg", "50% 45%")}
BMKG_URL = "bmkg.go.id/cuaca/prakiraan-cuaca/73.01.05.2002"
D = json.load(open(H / "data/bmkg_patikarya.json")); NOW = D["now"]
PER3 = D.get("langkah", 1) == 3  # data API BMKG per 3 jam (update_bmkg_api.py)
TGL = dt.date.fromisoformat(NOW["tanggal"]) + dt.timedelta(BESOK); HRS = {int(k): v for k, v in D["days"][TGL.isoformat()].items()}
LAT, LON = -6.13, 120.47
def sunset_min(d):
    g = 2*math.pi/365*(d.timetuple().tm_yday-1)
    eot = 229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    dec = 0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(math.radians(LAT))*math.cos(dec))-math.tan(math.radians(LAT))*math.tan(dec)))
    return round(720-4*(LON-ha)-eot+480)
hm = lambda m: f"{m//60:02d}.{m%60:02d}"
kmh = lambda x: f"{x:g}".replace(".", ",")
HARI = ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
BULAN = ["","Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
DTXT = f"{HARI[TGL.weekday()]} · {TGL.day} {BULAN[TGL.month]} {TGL.year}"
SS = sunset_min(TGL); SH = SS // 60
SCORE = {"Cerah": 5, "Cerah Berawan": 4, "Berawan": 3, "Udara Kabur": 2, "Hujan Ringan": 1, "Hujan Sedang": 1, "Petir": 0, "Hujan Petir": 0}
KIND = {"Cerah": "sun", "Cerah Berawan": "suncloud", "Berawan": "cloud", "Udara Kabur": "haze", "Hujan Ringan": "rain", "Hujan Sedang": "rain", "Petir": "bolt", "Hujan Petir": "bolt"}
def ic(kind, s=84, c="#FBF4EC"):
    cloud = f'<path d="M30 78a18 18 0 0 1 4-35 26 26 0 0 1 50-4 20 20 0 0 1 2 39z" fill="{c}"/>'
    sun = lambda cx, cy, r: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FDB15D"/>'
    rays = "".join(f'<path d="M60 14v12" stroke="#FDB15D" stroke-width="7" stroke-linecap="round" transform="rotate({a} 60 60)"/>' for a in range(0, 360, 45))
    b = {"cloud": cloud, "sun": sun(60, 60, 22) + rays,
         "suncloud": sun(44, 44, 18) + '<g transform="translate(14,10) scale(.9)">' + cloud + '</g>',
         "haze": '<path d="M16 44h88M26 62h68M16 80h88M30 98h60" stroke="#E6C89B" stroke-width="8" stroke-linecap="round"/>',
         "rain": f'<g transform="translate(0,-8)">{cloud}</g>' + "".join(f'<path d="M{x} 78l-7 18" stroke="#7BA7B6" stroke-width="7" stroke-linecap="round"/>' for x in (38, 56, 74)),
         "bolt": f'<g transform="translate(0,-10)">{cloud}</g><path d="M64 66L48 92h14l-6 20 24-30H66l8-16z" fill="#FDB15D"/>',
         "sunset": f'<path d="M20 78h80" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M34 78a26 26 0 0 1 52 0z" fill="#FF8A5C"/>' + "".join(f'<path d="M60 20v12" stroke="#FDB15D" stroke-width="6" stroke-linecap="round" transform="rotate({a} 60 78)"/>' for a in (-60, -30, 0, 30, 60)) + f'<path d="M34 94h52M44 106h32" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',
         "wind": f'<path d="M14 48h58a12 12 0 1 0-12-12M14 70h76a12 12 0 1 1-12 12M14 92h40" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>',
         "drop": '<path d="M60 18C60 18 34 52 34 72a26 26 0 0 0 52 0C86 52 60 18 60 18z" fill="#7BA7B6"/>',
         "umb": f'<path d="M14 62a46 46 0 0 1 92 0z" fill="#FF8A5C"/><path d="M60 62v32a8 8 0 0 1-16 0" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/>',
         "therm": f'<rect x="50" y="16" width="20" height="62" rx="10" fill="none" stroke="{c}" stroke-width="6"/><circle cx="60" cy="88" r="16" fill="#FF8A5C"/><rect x="56" y="40" width="8" height="46" fill="#FF8A5C"/>',
         "info": f'<circle cx="60" cy="60" r="44" fill="#FF8A5C"/><rect x="54" y="32" width="12" height="36" rx="6" fill="{c}"/><circle cx="60" cy="84" r="7" fill="{c}"/>',
         "chat": f'<path d="M60 16a42 40 0 1 1-20 75L18 100l8-20A42 40 0 0 1 60 16z" fill="#FF8A5C"/><path d="M42 56h36M42 70h24" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'}[kind]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 120 120">{b}</svg>'
# ---------- olah data ----------
hours = sorted(h for h in HRS if h >= (6 if BESOK else int(NOW["jam"][:2])))
tmax = max(HRS[h]["t"] for h in hours); hmax = min(h for h in hours if HRS[h]["t"] == tmax)
segs = []
for h in hours:
    c = HRS[h]["c"]
    if segs and segs[-1]["c"] == c and segs[-1]["b"] == h - 1: segs[-1]["b"] = h
    else: segs.append({"c": c, "a": h, "b": h})
wet = lambda c: "Hujan" in c or "Petir" in c
m = []
for sg in segs:
    if m and not wet(sg["c"]) and not wet(m[-1]["c"]) and m[-1]["b"] == sg["a"] - 1:
        m[-1]["b"] = sg["b"]; cs = [HRS[h]["c"] for h in range(m[-1]["a"], sg["b"]+1)]; m[-1]["c"] = max(cs, key=cs.count)
    else: m.append(dict(sg))
segs = []
for sg in m:  # pecah blok kering yang panjang di jam senja (SH-1) dan malam (20) agar mudah dibaca
    cuts = [x for x in (SH - 1, 20) if sg["a"] < x < sg["b"]] if not wet(sg["c"]) else []
    a = sg["a"]
    for x in cuts + [sg["b"] + 1]:
        cs = [HRS[h]["c"] for h in range(a, x)]; segs.append({"c": max(cs, key=cs.count), "a": a, "b": x - 1}); a = x
if PER3: segs = [{"c": HRS[h]["c"], "a": h, "b": h} for h in hours]
rain = [s for s in segs if wet(s["c"])]
rng = lambda s: f'{s["a"]:02d}.00' if s["a"] == s["b"] else f'{s["a"]:02d}.00–{(s["b"]+1)%24:02d}.00'
winds = [HRS[h]["w"] for h in hours]
win = [h for h in (SH-1, SH, SH+1) if h in HRS]
avg = sum(SCORE[HRS[h]["c"]] for h in win) / len(win)
if avg >= 3.5: DOTS, LABEL, WHY = 4, "Peluang bagus", "Langit relatif terbuka, matahari dan warna senja kemungkinan terlihat jelas."
elif avg >= 2.5: DOTS, LABEL, WHY = 3, "Peluang sedang", ((f"Hujan ringan diperkirakan reda sekitar jam {SH:02d}.00. " if any("Hujan" in HRS[h]["c"] for h in win if h < SH) else "Berawan: ") + "matahari bisa terlihat, tapi awan mungkin menutupi sebagian cakrawala.").replace(". matahari", ". Matahari")
elif avg >= 1.5: DOTS, LABEL, WHY = 2, "Kurang cerah", "Langit cenderung kabur atau hujan ringan, warna senja mungkin pudar."
elif any("Petir" in HRS[h]["c"] for h in win): DOTS, LABEL, WHY = 1, "Kurang pas untuk senja", "BMKG memprakirakan petir sekitar jam senja. Utamakan keselamatan."
else: DOTS, LABEL, WHY = 1, "Kemungkinan tertutup hujan", "Hujan ringan diprakirakan turun sekitar jam senja, matahari kemungkinan tertutup awan."
# Ubah label prediksi senja secara manual (None = otomatis dari data BMKG)
OVERRIDE = {"2026-12-22": (3, "Peluang sedang", "BMKG memprakirakan hujan ringan sekitar jam senja, tapi awan bisa terbuka sewaktu-waktu. Pantau langit menjelang 18.00.")}
if TGL.isoformat() in OVERRIDE: DOTS, LABEL, WHY = OVERRIDE[TGL.isoformat()]
def seg_text(s):
    c, a, b = s["c"], s["a"], s["b"]
    if "Petir" in c: return "Ada petir", "Hindari pantai, laut & kayak dulu"
    if "Hujan" in c and a <= SH <= b: return "Hujan ringan saat senja", f"Sunset {hm(SS)}, pantau langit sebelum ke pantai"
    if "Hujan" in c: return c, ("Waktunya istirahat di kamar" if a >= 22 else "Makan malam di area beratap" if a >= 19 else "Ngopi dulu di resto, tunggu reda")
    if a <= SH <= b + 1 and a >= 15: return f"{c}, tidak hujan", f"Matahari terbenam {hm(SS)}, siap ke pantai!"
    if a >= 19: return f"{c}, nyaman", "Enak untuk makan malam & santai"
    return (f"{c} & terik" if max(HRS[h]["t"] for h in range(a, b+1)) >= 32 else c), f"Paling panas {tmax}°C sekitar jam {hmax:02d}.00" if a <= hmax <= b else "Cocok untuk santai di taman & pantai"
# ---------- tampilan ----------
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#bbb;font-family:Montserrat,sans-serif}
.s{position:relative;overflow:hidden;width:1080px;height:1920px;margin:30px auto;background:#1d140e}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,8,4,.62) 0%,rgba(15,8,4,.2) 30%,rgba(15,8,4,.25) 52%,rgba(15,8,4,.75) 100%)}
.sh{color:#FBF4EC;text-shadow:0 3px 18px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.55)}
.top{position:absolute;left:64px;right:64px;top:150px;display:flex;align-items:center;justify-content:space-between}
.pill{font-weight:800;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:#FBF4EC;background:rgba(15,8,4,.45);border:1px solid rgba(251,244,236,.35);padding:12px 20px;border-radius:999px}
.hd{position:absolute;left:64px;right:64px;top:300px}
.ttl{font-family:'Playfair Display',serif;font-weight:600;font-size:104px;line-height:1}
.ttl i{font-style:italic;font-weight:500;color:#FDB15D}
.date{font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;color:#FDB15D;margin-top:14px}
.big{font-family:'Playfair Display',serif;font-weight:600;font-size:250px;line-height:.92}
.big sup{font-size:100px;vertical-align:top;position:relative;top:26px}
.desc{font-family:'Playfair Display',serif;font-style:italic;font-weight:500;font-size:72px}
.unit{font-weight:700;font-size:25px;letter-spacing:.2em;text-transform:uppercase}
.chips{display:flex;gap:16px;margin-top:30px}
.chip{display:flex;align-items:center;gap:12px;background:rgba(15,8,4,.5);border:1px solid rgba(251,244,236,.35);border-radius:28px;padding:14px 24px 14px 16px;font-weight:700;font-size:25px}
.chip small{display:block;font-size:16px;letter-spacing:.14em;text-transform:uppercase;color:#FDB15D;font-weight:800}
.card{position:absolute;left:48px;right:48px;bottom:250px;background:rgba(251,244,236,.95);border-radius:36px;padding:28px 40px 22px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.kicker{font-weight:800;font-size:19px;letter-spacing:.22em;text-transform:uppercase;color:#C0592C;margin-bottom:6px}
.row{display:flex;align-items:center;gap:24px;padding:13px 0;border-bottom:1.5px solid rgba(138,95,72,.2)}
.row:last-of-type{border-bottom:none}
.row .t{font-family:'Playfair Display',serif;font-weight:600;font-size:40px;color:#C0592C;width:250px;flex:none;line-height:1.05}
.row .t small{display:block;font-family:Montserrat;font-weight:700;font-size:18px;letter-spacing:.12em;color:#7A5039;margin-top:6px}
.row .l b{display:block;font-weight:800;font-size:28px;color:#3B2819}
.row .l span{font-size:22px;color:#6B4C3B}
.ico{flex:none;width:88px;height:88px;border-radius:24px;background:#5A3E31;display:flex;align-items:center;justify-content:center}
.ft{display:flex;justify-content:space-between;margin-top:12px;padding-top:14px;border-top:1.5px solid rgba(138,95,72,.3);font-weight:800;font-size:16px;letter-spacing:.18em;text-transform:uppercase;color:#7A5039}
.note{font-weight:600;font-size:18px;color:#6B4C3B;margin-top:10px}
.v{display:flex;align-items:center;gap:20px}
.v b{font-family:'Playfair Display',serif;font-weight:600;font-size:54px;color:#A84A24;line-height:1}
.dots{display:flex;gap:10px;margin-left:auto}
.dots i{width:24px;height:24px;border-radius:50%;background:rgba(138,95,72,.25)}
.dots i.on{background:linear-gradient(135deg,#FDB15D,#FF8A5C)}
.why{font-size:23px;line-height:1.35;color:#4B3224;margin-top:10px;font-weight:500}
.hrs{display:flex;gap:12px;margin-top:18px}
.h{flex:1;background:#5A3E31;border-radius:22px;padding:12px 6px 10px;text-align:center;color:#FBF4EC}
.h .j{font-weight:800;font-size:21px;color:#FDB15D}
.h .c{font-weight:700;font-size:16px;min-height:20px}
.h .tt{font-family:'Playfair Display',serif;font-weight:600;font-size:28px}
.h.now{outline:4px solid #FF8A5C}
.cta{display:flex;align-items:center;gap:22px;margin-top:18px;background:#5A3E31;border-radius:26px;padding:16px 22px;color:#FBF4EC}
.cta b{display:block;font-weight:800;font-size:27px}
.cta span{font-size:21px;color:#E6C89B}
.cta u{text-decoration:none;font-weight:700;color:#FDB15D;font-size:20px;display:block;margin-top:4px}
.est{display:inline-block;margin-top:22px;font-weight:800;font-size:21px;letter-spacing:.18em;text-transform:uppercase;color:#fff;background:linear-gradient(90deg,#FDB15D,#FF8A5C);padding:10px 22px;border-radius:999px;text-shadow:none}
"""
EST = '<div class="est">Hanya perkiraan</div>'
top = f'<div class="top"><img src="{LOGO}" style="width:250px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))" alt=""><span class="pill">Pantai Sunari</span></div>'
def row(t, kind, b, sp, small=""):
    tt = f'<div class="t">{t}{f"<small>{small}</small>" if small else ""}</div>' if t else ""
    return f'<div class="row">{tt}<div class="ico">{ic(kind, 60)}</div><div class="l"><b>{b}</b><span>{sp}</span></div></div>'
# frame 1
tmin = min(HRS[h]["t"] for h in hours)
know = [row("", "therm", f"Paling panas {tmax}°C, sekitar jam {hmax:02d}.00", "Pakai tabir surya & minum air yang cukup") if tmax >= 31 else row("", "therm", f"Suhu {tmin}–{tmax}°C, tidak terlalu panas", "Bawa jaket tipis untuk malam hari")]
if rain: know.append(row("", "umb", ("Hujan ringan sekitar jam " if PER3 else "Hujan ringan jam ") + (", ".join(rng(s) for s in rain[:-1]) + " & " if len(rain) > 1 else "") + rng(rain[-1]), "Bawa payung tipis atau jas hujan"))
know.append(row("", "wind", f"Angin {round(min(winds))}–{round(max(winds))} km/jam dari {NOW['dir']}", "Hati-hati saat naik kayak"))
f1 = f'''<div class="s" id="story-1-cuaca-hari-ini"><img class="bg" src="{P}{FOTO[1][0]}" style="object-position:{FOTO[1][1]}{CAP.get(FOTO[1][0], "")}" alt=""><div class="veil"></div>{top}
 <div class="hd sh"><div class="ttl">Cuaca <i>Hari Ini</i></div><div class="date">{DTXT}</div>{EST}
  <div style="display:flex;align-items:center;gap:24px;margin-top:30px">{ic(KIND.get(NOW["c"], "cloud"), 200)}<div class="big">{NOW["t"]}<sup>°C</sup></div></div>
  <div class="desc" style="margin-top:6px">{NOW["c"]}</div><div class="unit" style="margin-top:12px">{"Perkiraan pukul" if PER3 else "Pukul"} {NOW["jam"]} WITA · Patikarya, Selayar</div>
  <div class="chips"><div class="chip">{ic("drop", 46)}<div><small>Lembap</small>{NOW["rh"]}%</div></div><div class="chip">{ic("wind", 46)}<div><small>Angin</small>{kmh(NOW["w"])} km/jam</div></div><div class="chip">{ic("sunset", 46)}<div><small>Sunset</small>{hm(SS)}</div></div></div></div>
 <div class="card"><div class="kicker">Yang perlu kamu tahu</div>{"".join(know)}<div class="note">Hanya perkiraan, cuaca bisa berubah sewaktu-waktu.</div><div class="ft"><span>Sumber: bmkg.go.id</span><span>Geser →</span></div></div></div>'''
if BESOK:
    cs = [HRS[h]["c"] for h in hours]; utama = max(cs, key=cs.count)
    dini = "Dini hari hujan ringan, " if wet(HRS.get(3, {"c": ""})["c"]) else ""
    f1 = f'''<div class="s" id="story-1-cuaca-besok"><img class="bg" src="{P}{FOTO[1][0]}" style="object-position:{FOTO[1][1]}" alt=""><div class="veil"></div>{top}
 <div class="hd sh"><div class="ttl">Cuaca <i>Besok</i></div><div class="date">{DTXT}</div>{EST}
  <div style="display:flex;align-items:center;gap:24px;margin-top:30px">{ic(KIND[utama], 190)}<div class="big" style="font-size:190px">{min(HRS[h]["t"] for h in hours)}–{tmax}<sup style="font-size:70px;top:18px">°C</sup></div></div>
  <div class="desc" style="margin-top:16px">{utama}</div><div class="unit" style="margin-top:12px">Perkiraan 06.00–23.00 · Patikarya, Selayar</div>
  <div class="chips"><div class="chip">{ic("wind", 46)}<div><small>Angin</small>{round(min(winds))}–{round(max(winds))} km/jam</div></div><div class="chip">{ic("sunset", 46)}<div><small>Sunset</small>{hm(SS)}</div></div></div></div>
 <div class="card"><div class="kicker">Yang perlu kamu tahu</div>{row("", "umb", "Hujan ringan jam " + " & ".join(rng(s) for s in rain), dini + "bawa payung siang hari" if dini else "Bawa payung tipis atau jas hujan")}{row("", "sun", "Waktu terbaik: pagi & sore", "Main di pantai jam 07.00–11.00 atau setelah 16.00")}{row("", "sunset", f"{LABEL} untuk senja", f"Matahari terbenam {hm(SS)} WITA")}<div class="note">Hanya perkiraan, cuaca bisa berubah sewaktu-waktu.</div><div class="ft"><span>Sumber: bmkg.go.id</span><span>Geser →</span></div></div></div>'''
# frame 2
rows2 = "".join(row(rng(s), KIND.get(s["c"], "cloud") if not (s["a"] <= SH <= s["b"]+1 and s["a"] >= 15 and "Hujan" not in s["c"]) else "sunset", *seg_text(s),
                    small=(lambda ts: f"{min(ts)}°C" if min(ts) == max(ts) else f"{min(ts)}–{max(ts)}°C")([HRS[h]["t"] for h in range(s["a"], s["b"]+1)])) for s in segs)
f2 = f'''<div class="s" id="story-2-jam-berapa"><img class="bg" src="{P}{FOTO[2][0]}" style="object-position:{FOTO[2][1]}{CAP.get(FOTO[2][0], "")}" alt=""><div class="veil" style="background:linear-gradient(180deg,rgba(15,8,4,.78) 0%,rgba(15,8,4,.45) 30%,rgba(15,8,4,.2) 50%,rgba(15,8,4,.75) 100%)"></div>{top}
 <div class="hd sh"><div class="ttl">Jam <i>Berapa?</i></div><div class="date">Cuaca per {"3 jam" if PER3 else "jam"} hari ini · WITA</div>{EST}</div>
 <div class="card">{rows2}<div class="note">Hanya perkiraan dari data per {"3 jam" if PER3 else "jam"} BMKG (pembaruan {D["update"]}). Cuaca bisa berubah sewaktu-waktu.</div><div class="ft"><span>Sumber: bmkg.go.id</span><span>Geser →</span></div></div></div>'''
# frame 3
strip = "".join(f'<div class="h{" now" if h == SH else ""}"><div class="j">{h:02d}.00</div>{ic(KIND[HRS[h]["c"]], 70)}<div class="c">{HRS[h]["c"]}</div><div class="tt">{HRS[h]["t"]}°</div></div>' for h in (hours if PER3 else range(SH-2, SH+2)) if h in HRS)
dots = "".join(f'<i class="{"on" if k < DOTS else ""}"></i>' for k in range(4))
f3 = f'''<div class="s" id="story-3-prediksi-senja"><img class="bg" src="{P}{FOTO[3][0]}" style="object-position:{FOTO[3][1]}" alt=""><div class="veil"></div>{top}
 <div class="hd sh"><div class="ttl">Prediksi <i>Senja</i></div><div class="date">{DTXT}</div>{EST}
  <div class="unit" style="margin-top:36px">Matahari terbenam</div><div class="big" style="font-size:220px">{hm(SS)}</div><div class="unit" style="margin-top:12px">{f"WITA · Golden hour mulai {hm(SS-40)}" if DOTS >= 2 else "WITA · Pantai Sunari"}</div></div>
 <div class="card"><div class="v"><b>{LABEL}</b><div class="dots">{dots}</div></div><div class="why">{WHY}</div><div class="hrs">{strip}</div>
  <div class="cta">{ic("info", 64, "#5A3E31")}<div><b>Ini hanya perkiraan, bukan jaminan</b><span>Cuaca bisa berubah. Cek info terbaru di BMKG:</span><u>{BMKG_URL}</u></div></div><div class="ft"><span>Pantai Sunari · Selayar</span><span>{TAG}</span></div></div></div>'''
if BESOK:
    f2 = f2.replace("jam hari ini", "jam besok"); f3 = f3.replace("Prediksi <i>Senja</i>", "Senja <i>Besok</i>")
(H / ("story_besok.html" if BESOK else "story_hari_ini.html")).write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{f1}{f2}{f3}</body></html>')
print(DTXT, hm(SS), LABEL, [(rng(s), s["c"]) for s in segs])
