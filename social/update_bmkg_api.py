"""Ambil prakiraan BMKG lewat API resmi (per 3 jam) menjadi data/bmkg_patikarya.json.
Usage: python3 social/update_bmkg_api.py [file.json]   (tanpa file: unduh langsung)
Nilai hanya disimpan pada jam yang diberikan BMKG ("langkah": 3), jam di antaranya tidak diisi."""
import sys, json, subprocess, pathlib, datetime as dt
URL = "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=73.01.05.2002"
raw = open(sys.argv[1]).read() if len(sys.argv) > 1 else subprocess.run(["curl", "-fsSL", "-m", "30", URL], check=True, capture_output=True, text=True).stdout
rows = [r for g in json.loads(raw)["data"][0]["cuaca"] for r in g]
ARAH = {"N": "Utara", "NE": "Timur Laut", "E": "Timur", "SE": "Tenggara", "S": "Selatan", "SW": "Barat Daya", "W": "Barat", "NW": "Barat Laut"}
BLN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
days = {}
for r in rows:
    t = dt.datetime.fromisoformat(r["local_datetime"])
    days.setdefault(t.date().isoformat(), {})[t.hour] = dict(c=r["weather_desc"], t=r["t"], rh=r["hu"], w=r["ws"])
r = rows[0]; t = dt.datetime.fromisoformat(r["local_datetime"])
now = {"tanggal": t.date().isoformat(), "jam": f"{t:%H.%M}", "t": r["t"], "c": r["weather_desc"], "rh": r["hu"], "w": r["ws"], "dir": ARAH.get(r["wd"], r["wd"])}
u = dt.datetime.fromisoformat(r["analysis_date"]) + dt.timedelta(hours=8)  # UTC -> WITA
upd = f"{u.day} {BLN[u.month]} {u.year} {u:%H.%M} WITA"
json.dump({"sumber": "API BMKG prakiraan cuaca 73.01.05.2002 Patikarya", "update": upd, "langkah": 3, "now": now, "days": days}, open(pathlib.Path(__file__).parent / "data/bmkg_patikarya.json", "w"), ensure_ascii=False)
print("update:", upd, now)
